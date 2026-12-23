"""
Import ALL local files from Analog_Electronics_Lab into ae-lab-studio/public/materials/,
compile browser-viewable PDF albums for slides, manuals, lab photos, and 371 HEIC raw textbook scans,
and generate:
  - public/materials-manifest.json
  - public/textbook-corpus.json
  - public/ppt-corpus.json
  - public/notes-corpus.json
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shutil
import zipfile
from pathlib import Path

import docx
import fitz
import pillow_heif
from PIL import Image, ImageOps

pillow_heif.register_heif_opener()

SRC_ROOT = Path(r"C:\Users\Charl\Desktop\05_Coursework\Sophomore_Fall\Analog_Electronics_Lab")
APP_ROOT = Path(r"C:\Users\Charl\.gemini\antigravity\scratch\ae-lab-studio")
PUB_DIR = APP_ROOT / "public"
MAT_DIR = PUB_DIR / "materials"

LAB_DIRS = {
    "lab1": SRC_ROOT / "Lab1_Common_Emitter_Amp",
    "lab2": SRC_ROOT / "Lab2_Two_Stage_RC_Coupled_Amp",
    "lab3": SRC_ROOT / "Lab3_Diff_DC_Amplifier",
    "lab4": SRC_ROOT / "Lab4_Negative_Feedback_Amp",
    "lab5": SRC_ROOT / "Lab5",
}

LAB_NAMES = {
    "lab1": "实验1 共射单管放大电路",
    "lab2": "实验2 两级阻容耦合放大电路",
    "lab3": "实验3 差动直流放大电路",
    "lab4": "实验4 负反馈放大电路",
    "lab5": "实验5 集成运放波形变换电路",
    "general": "公共课程资料与仪器规范",
}


def fmt_size(n: int) -> str:
    if n >= 1024 * 1024:
        return f"{n / (1024 * 1024):.2f} MB"
    if n >= 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n} B"


def safe_ascii_name(name: str, prefix: str = "") -> str:
    stem = Path(name).stem
    ext = Path(name).suffix.lower()
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip("_")
    if not cleaned or len(cleaned) < 2:
        h = hashlib.md5(name.encode("utf-8")).hexdigest()[:8]
        cleaned = f"file_{h}"
    if prefix:
        cleaned = f"{prefix}_{cleaned}"
    return f"{cleaned}{ext}"


def copy_file(src: Path, rel_dst: str) -> tuple[Path, int]:
    dst = MAT_DIR / rel_dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return dst, dst.stat().st_size


def images_to_pdf(
    img_paths: list[Path],
    out_pdf: Path,
    max_dim: int = 1600,
    jpeg_quality: int = 80,
) -> tuple[int, int]:
    """Assemble raster/HEIC images into a clean, browser-viewable multi-page PDF."""
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf = fitz.open()
    page_count = 0
    for p in img_paths:
        try:
            with Image.open(p) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode not in ("RGB", "L"):
                    im = im.convert("RGB")
                elif im.mode == "L":
                    im = im.convert("RGB")
                w, h = im.size
                if max(w, h) > max_dim:
                    ratio = max_dim / float(max(w, h))
                    im = im.resize((max(1, int(w * ratio)), max(1, int(h * ratio))), Image.Resampling.LANCZOS)
                w, h = im.size
                buf = io.BytesIO()
                im.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
                jpg_bytes = buf.getvalue()
            # Keep natural aspect ratio in PDF points (scale to ~842pt longest edge)
            pt_scale = 842.0 / max(w, h)
            pw, ph = w * pt_scale, h * pt_scale
            page = pdf.new_page(width=pw, height=ph)
            page.insert_image(fitz.Rect(0, 0, pw, ph), stream=jpg_bytes)
            page_count += 1
        except Exception as e:
            print(f"[WARN] Skipping image {p.name}: {e}")
    pdf.save(str(out_pdf), deflate=True, garbage=3)
    pdf.close()
    return page_count, out_pdf.stat().st_size


def zip_files(files: list[tuple[Path, str]], out_zip: Path) -> int:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp, arcname in files:
            zf.write(fp, arcname)
    return out_zip.stat().st_size


def extract_pdf_pages(
    pdf_path: Path,
    doc_key: str,
    doc_label: str,
    doc_file: str,
    pdf_url: str,
    chapter_id: str,
    chapter_name: str,
    records: list[dict],
) -> int:
    doc = fitz.open(str(pdf_path))
    total = len(doc)
    for idx in range(total):
        txt = doc[idx].get_text("text") or ""
        txt = re.sub(r"[ \t]+", " ", txt)
        txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
        first_line = next((ln.strip() for ln in txt.splitlines() if len(ln.strip()) >= 3), f"{doc_label} 第 {idx + 1} 页")
        records.append(
            {
                "id": f"note-{doc_key}-p{idx + 1}",
                "docKey": doc_key,
                "docLabel": doc_label,
                "docFile": doc_file,
                "pdfUrl": pdf_url,
                "pageNum": idx + 1,
                "totalPages": total,
                "chapterId": chapter_id,
                "chapter": chapter_name,
                "title": first_line[:90],
                "text": txt if txt else f"{doc_label} 第 {idx + 1} 页（扫描图像或电路截图页）",
            }
        )
    doc.close()
    return total


def extract_docx_textbook(
    docx_path: Path,
    doc_file_label: str,
    corpus: list[dict],
    start_counter: int,
) -> int:
    d = docx.Document(str(docx_path))
    cur_chapter = doc_file_label
    cur_section = "正文"
    cur_sub = ""
    para_idx = 0
    cid = start_counter

    def add_record(text: str) -> None:
        nonlocal para_idx, cid, cur_chapter, cur_section, cur_sub
        t = re.sub(r"\s+", " ", text).strip()
        if len(t) < 6:
            return
        if re.match(r"^(第[一二三四五六七八九十\d]+[章篇部分]|实验[一二三四五六七八九十\d]+)", t):
            cur_chapter = t[:42]
        elif re.match(r"^(\d+\.\d+|[一二三四五六七八九十]+、)", t) and len(t) < 48:
            cur_section = t[:42]
        elif re.match(r"^(\d+\.\d+\.\d+|\(\d+\)|（\d+）)", t) and len(t) < 48:
            cur_sub = t[:42]

        para_idx += 1
        cid += 1
        corpus.append(
            {
                "id": f"tb-{cid:05d}",
                "sourceKind": "word_textbook",
                "docFile": doc_file_label,
                "paraIndex": para_idx,
                "chapter": cur_chapter,
                "section": cur_section,
                "subHeading": cur_sub,
                "page": f"P{max(1, (para_idx // 14) + 1)}",
                "searchPrefix": t[:24],
                "text": t,
            }
        )

    for p in d.paragraphs:
        add_record(p.text)
    for tbl in d.tables:
        for row in tbl.rows:
            cells = [re.sub(r"\s+", " ", c.text).strip() for c in row.cells]
            joined = " | ".join([c for c in cells if c])
            if len(joined) >= 8:
                add_record(joined)
    return cid


def main() -> None:
    if MAT_DIR.exists():
        shutil.rmtree(MAT_DIR)
    MAT_DIR.mkdir(parents=True, exist_ok=True)

    manifest_files: list[dict] = []
    textbook_corpus: list[dict] = []
    ppt_corpus: list[dict] = []
    notes_corpus: list[dict] = []
    deck_counts: dict[str, int] = {}

    def register(
        fid: str,
        category: str,
        title: str,
        file_name: str,
        url_path: str,
        ext: str,
        size_bytes: int,
        chapter_id: str,
        indexed: bool,
        note: str,
        preview_pdf_url: str | None = None,
        pages: int | None = None,
    ) -> None:
        item: dict = {
            "id": fid,
            "category": category,
            "title": title,
            "fileName": file_name,
            "urlPath": url_path,
            "ext": ext.lstrip(".").lower(),
            "sizeBytes": size_bytes,
            "sizeLabel": fmt_size(size_bytes),
            "chapterId": chapter_id,
            "indexed": indexed,
            "note": note,
        }
        if preview_pdf_url:
            item["previewPdfUrl"] = preview_pdf_url
        if pages is not None:
            item["pages"] = pages
        manifest_files.append(item)

    # ------------------------------------------------------------------
    # 1. Five Official Lab Reports (PDF + TEX + build scripts)
    # ------------------------------------------------------------------
    report_specs = [
        ("lab1", "Lab1_Common_Emitter_Amp/04_Report", "Lab1_Report", "实验1 正式实验报告（共射单管放大电路）"),
        ("lab2", "Lab2_Two_Stage_RC_Coupled_Amp/04_Report", "Lab2_Report", "实验2 正式实验报告（两级阻容耦合放大电路）"),
        ("lab3", "Lab3_Diff_DC_Amplifier/04_Report", "Lab3_Report", "实验3 正式实验报告（差动直流放大电路）"),
        ("lab4", "Lab4_Negative_Feedback_Amp/04_Report", "Lab4_Report", "实验4 正式实验报告（负反馈放大电路）"),
        ("lab5", "Lab5/04_Report", "Lab5_Report", "实验5 正式实验报告（集成运放波形变换电路）"),
    ]
    for ch_id, rel_dir, stem, title in report_specs:
        pdf_src = SRC_ROOT / rel_dir / f"{stem}.pdf"
        tex_src = SRC_ROOT / rel_dir / f"{stem}.tex"
        ps1_src = SRC_ROOT / rel_dir / "build" / "compile.ps1"
        if pdf_src.exists():
            dst_rel = f"reports/{stem}.pdf"
            dst, sz = copy_file(pdf_src, dst_rel)
            pages = extract_pdf_pages(
                dst, f"report-{ch_id}", title, f"{stem}.pdf", f"materials/{dst_rel}", ch_id, LAB_NAMES[ch_id], notes_corpus
            )
            register(
                f"report-{ch_id}-pdf",
                "实验正式报告",
                f"{title} · PDF（{pages} 页）",
                f"{stem}.pdf",
                f"materials/{dst_rel}",
                "pdf",
                sz,
                ch_id,
                True,
                f"XeLaTeX 编译成品报告，含原理推导、Multisim 仿真图、硬件实测表与思考题完整解答（{pages} 页可在线翻阅与检索）",
                preview_pdf_url=f"materials/{dst_rel}",
                pages=pages,
            )
        if tex_src.exists():
            dst_rel = f"reports/{stem}.tex"
            _, sz = copy_file(tex_src, dst_rel)
            # Also index key LaTeX report paragraphs into textbook_corpus for direct citation lookup
            tex_text = tex_src.read_text(encoding="utf-8", errors="replace")
            body_m = re.search(r"\\begin\{document\}(.*)\\end\{document\}", tex_text, re.S)
            body = body_m.group(1) if body_m else tex_text
            cur_sec = LAB_NAMES[ch_id]
            p_idx = 0
            for raw_blk in re.split(r"\n\s*\n", body):
                sec_m = re.search(r"\\report(?:sub)?heading\{([^}]+)\}", raw_blk)
                if sec_m:
                    cur_sec = sec_m.group(1).strip()
                clean = re.sub(r"\\(?:includegraphics|caption|label|begin|end|centering|vspace|hspace|toprule|midrule|bottomrule|reportheading|reportsubheading|textbf|texttt|mathrm|sim|approx|parallel|left|right)\b(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", raw_blk)
                clean = re.sub(r"[%].*", "", clean)
                clean = re.sub(r"[{}\\]", "", clean)
                clean = re.sub(r"\s+", " ", clean).strip()
                if len(clean) >= 24:
                    p_idx += 1
                    textbook_corpus.append(
                        {
                            "id": f"rep-{ch_id}-{p_idx:03d}",
                            "sourceKind": "word_textbook",
                            "docFile": f"{stem}.tex",
                            "paraIndex": p_idx,
                            "chapter": LAB_NAMES[ch_id],
                            "section": cur_sec[:42],
                            "subHeading": "",
                            "page": f"§{p_idx}",
                            "searchPrefix": clean[:24],
                            "text": clean,
                        }
                    )
            register(
                f"report-{ch_id}-tex",
                "实验正式报告",
                f"{title} · LaTeX 源码",
                f"{stem}.tex",
                f"materials/{dst_rel}",
                "tex",
                sz,
                ch_id,
                True,
                "完整 LaTeX 源文件，支持直接下载与本地重新编译",
            )
        if ps1_src.exists():
            dst_rel = f"reports/{ch_id}_compile.ps1"
            _, sz = copy_file(ps1_src, dst_rel)
            register(
                f"report-{ch_id}-ps1",
                "实验正式报告",
                f"{LAB_NAMES[ch_id]} · XeLaTeX 编译脚本",
                "compile.ps1",
                f"materials/{dst_rel}",
                "ps1",
                sz,
                ch_id,
                False,
                "PowerShell 一键双遍 XeLaTeX 编译脚本",
            )

    # ------------------------------------------------------------------
    # 2. Course Slides (assembled per-lab PDF + individual slide images)
    # ------------------------------------------------------------------
    slide_sources: list[tuple[str, str, str, list[Path]]] = [
        (
            "lab1",
            "lab1-slides.pdf",
            "实验1 课堂课件与雨课堂幻灯片合集",
            sorted((LAB_DIRS["lab1"] / "02_Course_Materials/Slides").glob("*.png"))
            + sorted((LAB_DIRS["lab1"] / "02_Course_Materials/Yuketang").glob("*.png"))
            + sorted((LAB_DIRS["lab1"] / "02_Course_Materials/Yuketang/雨课堂网页版_files").glob("slide_*.png")),
        ),
        (
            "lab2",
            "lab2-slides.pdf",
            "实验2 课堂课件原图合集",
            sorted(
                list((LAB_DIRS["lab2"] / "02_Course_Materials/Slides").glob("*.png"))
                + list((LAB_DIRS["lab2"] / "02_Course_Materials/Slides").glob("*.jpg"))
            ),
        ),
        (
            "lab3",
            "lab3-slides.pdf",
            "实验3 差动直流放大电路课件原图合集",
            sorted((LAB_DIRS["lab3"] / "02_Course_Materials/Slides").glob("*.png")),
        ),
        (
            "lab4",
            "lab4-slides.pdf",
            "实验4 负反馈放大电路课件原图合集",
            sorted((LAB_DIRS["lab4"] / "02_Course_Materials/Slides").glob("*.png")),
        ),
        (
            "lab5",
            "lab5-slides.pdf",
            "实验5 集成运放波形变换课件与课堂要求原图合集",
            sorted((LAB_DIRS["lab5"] / "课件").glob("*.jpg"))
            + sorted((LAB_DIRS["lab5"] / "课堂要求").glob("*.jpg")),
        ),
    ]
    for ch_id, pdf_name, title, imgs in slide_sources:
        if not imgs:
            continue
        out_pdf = MAT_DIR / "slides" / pdf_name
        pages, sz = images_to_pdf(imgs, out_pdf, max_dim=1600, jpeg_quality=82)
        deck_counts[pdf_name] = pages
        register(
            f"slides-{ch_id}-pdf",
            "课堂课件原图",
            f"{title}（{pages} 页）",
            pdf_name,
            f"materials/slides/{pdf_name}",
            "pdf",
            sz,
            ch_id,
            True,
            f"由本地 {pages} 张原始课件及课堂要求图片按顺序合成的高清翻页 PDF，支持站内逐页查看与下载",
            preview_pdf_url=f"materials/slides/{pdf_name}",
            pages=pages,
        )
        # Also copy individual slide images into a per-lab zip AND populate ppt_corpus entries
        zip_entries = []
        for idx, img_p in enumerate(imgs, start=1):
            arc = f"{idx:02d}_{img_p.name}"
            zip_entries.append((img_p, arc))
            ppt_corpus.append(
                {
                    "id": f"ppt-{ch_id}-{idx:03d}",
                    "sourceKind": "ppt",
                    "docFile": pdf_name,
                    "origName": img_p.name,
                    "materialUrl": f"materials/slides/{pdf_name}",
                    "pdfUrl": f"materials/slides/{pdf_name}",
                    "slideNum": idx,
                    "chapterId": ch_id,
                    "chapter": LAB_NAMES[ch_id],
                    "title": f"{LAB_NAMES[ch_id]} 课件第 {idx} 页 · {img_p.stem}",
                    "text": f"{LAB_NAMES[ch_id]} 课堂课件与要求原图第 {idx} 页，原文件名 {img_p.name}",
                }
            )
        zip_path = MAT_DIR / "slides" / f"{ch_id}-slides-originals.zip"
        zsz = zip_files(zip_entries, zip_path)
        register(
            f"slides-{ch_id}-zip",
            "课堂课件原图",
            f"{LAB_NAMES[ch_id]} · 课件原始图片打包（{len(imgs)} 张）",
            f"{ch_id}-slides-originals.zip",
            f"materials/slides/{ch_id}-slides-originals.zip",
            "zip",
            zsz,
            ch_id,
            False,
            f"无损保留 {len(imgs)} 张原分辨率课件 PNG/JPG 文件供离线下载",
        )

    # ------------------------------------------------------------------
    # 3. Lab Manuals (PDF + Scanned Manual Pages)
    # ------------------------------------------------------------------
    lab1_manual_pdf = LAB_DIRS["lab1"] / "02_Course_Materials/Lab_Manual/Lab9_Single_Stage_BJT_Amp_Part1.pdf"
    if lab1_manual_pdf.exists():
        dst, sz = copy_file(lab1_manual_pdf, "manuals/Lab9_Single_Stage_BJT_Amp_Part1.pdf")
        pages = extract_pdf_pages(
            dst,
            "manual-lab1-pdf",
            "实验指导书 · 单管共射放大电路（PDF）",
            lab1_manual_pdf.name,
            "materials/manuals/Lab9_Single_Stage_BJT_Amp_Part1.pdf",
            "lab1",
            LAB_NAMES["lab1"],
            notes_corpus,
        )
        register(
            "manual-lab1-pdf",
            "实验指导书",
            f"实验1 指导书原件（Lab9 单管放大 · {pages} 页）",
            lab1_manual_pdf.name,
            "materials/manuals/Lab9_Single_Stage_BJT_Amp_Part1.pdf",
            "pdf",
            sz,
            "lab1",
            True,
            "原始实验指导书 PDF，支持站内检索与逐页预览",
            preview_pdf_url="materials/manuals/Lab9_Single_Stage_BJT_Amp_Part1.pdf",
            pages=pages,
        )

    manual_img_groups = [
        ("lab1", "lab1-manual-scans.pdf", "实验1 指导书扫描页合集", sorted((LAB_DIRS["lab1"] / "02_Course_Materials/Lab_Manual").glob("*.jpg"))),
        ("lab2", "lab2-manual-scans.pdf", "实验2 指导书扫描页合集", sorted((LAB_DIRS["lab2"] / "02_Course_Materials/Lab_Manual").glob("*.jpg"))),
        ("lab3", "lab3-manual-scans.pdf", "实验3 差动放大指导书扫描页合集", sorted((LAB_DIRS["lab3"] / "02_Course_Materials/Lab_Manual").glob("*.jpg"))),
        ("lab4", "lab4-manual-scans.pdf", "实验4 负反馈指导书扫描页合集", sorted((LAB_DIRS["lab4"] / "02_Course_Materials/Lab_Manual").glob("*.jpg"))),
        ("general", "lab10-rc-bridge-oscillator.pdf", "拓展实验10 RC 桥式正弦波振荡器指导书", sorted((SRC_ROOT / "00_Course_Resources/Other_Lab_Manuals").glob("*.jpg"))),
    ]
    for ch_id, pdf_name, title, imgs in manual_img_groups:
        if not imgs:
            continue
        out_pdf = MAT_DIR / "manuals" / pdf_name
        pages, sz = images_to_pdf(imgs, out_pdf, max_dim=1600, jpeg_quality=82)
        deck_counts[pdf_name] = pages
        register(
            f"manual-{ch_id}-{Path(pdf_name).stem}",
            "实验指导书",
            f"{title}（{pages} 页）",
            pdf_name,
            f"materials/manuals/{pdf_name}",
            "pdf",
            sz,
            ch_id,
            True,
            f"本地 {pages} 张纸质实验指导书扫描原图合成的高清 PDF，可站内翻页与下载",
            preview_pdf_url=f"materials/manuals/{pdf_name}",
            pages=pages,
        )

    # ------------------------------------------------------------------
    # 4. Classroom Lecture Notes, Verbatim Audio Transcripts & Raw Data Logs
    # ------------------------------------------------------------------
    note_pdfs = [
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Common_Emitter_Amp_Lecture_Notes.pdf", "lab1-lecture-notes", "实验1 课堂讲解整理笔记"),
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Common_Emitter_Amp_Study_Log.pdf", "lab1-study-log", "实验1 实验学习记录与排错日志"),
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Mistakes_and_Questions_20260923.pdf", "lab1-mistakes", "实验1 常见误区与老师提问汇总"),
    ]
    for ch_id, src_p, key, title in note_pdfs:
        if src_p.exists():
            dst_rel = f"class-notes/{src_p.name}"
            dst, sz = copy_file(src_p, dst_rel)
            pages = extract_pdf_pages(
                dst, key, title, src_p.name, f"materials/{dst_rel}", ch_id, LAB_NAMES[ch_id], notes_corpus
            )
            register(
                f"note-{key}",
                "课堂录音与笔记",
                f"{title}（{pages} 页 PDF）",
                src_p.name,
                f"materials/{dst_rel}",
                "pdf",
                sz,
                ch_id,
                True,
                "课堂口述核实整理版 PDF，含公式推导与排错记录",
                preview_pdf_url=f"materials/{dst_rel}",
                pages=pages,
            )

    text_note_files: list[tuple[str, Path, str]] = [
        ("general", SRC_ROOT / "AGENTS.md", "模电实验目录工作规则（AGENTS.md）"),
        ("general", SRC_ROOT / "MEMORY.md", "实验 1–4 长期实测记录与排错总备忘（MEMORY.md）"),
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Teacher_Verbatim_20260922.txt", "实验1 老师课堂原话录音转写（2026-09-22）"),
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Common_Emitter_Amp_Lecture_Notes.tex", "实验1 课堂讲解整理 LaTeX 源码"),
        ("lab1", LAB_DIRS["lab1"] / "02_Course_Materials/Class_Notes/Lab1_Mistakes_and_Questions_20260923.tex", "实验1 常见误区与提问 LaTeX 源码"),
        ("lab1", LAB_DIRS["lab1"] / "01_Raw_Data/Image_Index.txt", "实验1 现场实拍照片索引"),
        ("lab2", LAB_DIRS["lab2"] / "01_Raw_Data/Lab2_InLab_Measured_Log_20261009.txt", "实验2 现场实测原始数据记录（2026-10-09）"),
        ("lab2", LAB_DIRS["lab2"] / "02_Course_Materials/Class_Notes/Lab2_Lab_Procedure.txt", "实验2 课堂操作步骤与注意事项"),
        ("lab2", LAB_DIRS["lab2"] / "02_Course_Materials/Class_Notes/Class_Audio_Transcripts/Class_Audio_Full_Segment_Transcript.txt", "实验2 老师课堂完整分段录音转写（含 1.5 倍改进要求）"),
        ("lab3", LAB_DIRS["lab3"] / "01_Raw_Data/Lab3_InLab_Measured_Log_20261016.txt", "实验3 现场实测原始数据记录（2026-10-16）"),
        ("lab3", LAB_DIRS["lab3"] / "02_Course_Materials/Class_Notes/Lab3_Teacher_Verbatim_20261016.txt", "实验3 老师课堂原话录音转写（2026-10-16）"),
        ("lab3", LAB_DIRS["lab3"] / "02_Course_Materials/Class_Notes/Lab3_Lecture_Notes_20261016.md", "实验3 课堂讲解核实整理笔记"),
        ("lab3", LAB_DIRS["lab3"] / "02_Course_Materials/Class_Notes/Lab3_Lab_Procedure_and_Precautions.txt", "实验3 现场调零与接线操作步骤"),
        ("lab4", LAB_DIRS["lab4"] / "02_Course_Materials/Class_Notes/20261023_Neg_Feedback_Lab_Raw_Transcript_Part01.txt", "实验4 老师课堂录音原始转写 · 片段 01"),
        ("lab4", LAB_DIRS["lab4"] / "02_Course_Materials/Class_Notes/20261023_Neg_Feedback_Lab_Raw_Transcript_Part02.txt", "实验4 老师课堂录音原始转写 · 片段 02（含电流串联预告）"),
        ("lab4", LAB_DIRS["lab4"] / "02_Course_Materials/Class_Notes/20261023_Neg_Feedback_Lab_Lecture_Notes.md", "实验4 负反馈课堂讲解核实笔记"),
        ("lab4", LAB_DIRS["lab4"] / "02_Course_Materials/Class_Notes/Extended_Prob02_Writing_and_Verification_Checklist.md", "实验4 拓展设计题（电流串联负反馈）写作与验证清单"),
        ("lab4", LAB_DIRS["lab4"] / "02_Course_Materials/Class_Notes/00_Lab_Guide_and_Instrument_Presets.md", "实验4 实验操作指南与仪器预设"),
        ("lab4", LAB_DIRS["lab4"] / "01_Raw_Data/Data_Records/Lab4_4Case_Gain_and_Rout_Analysis.md", "实验4 四工况增益与输出电阻实测分析"),
        ("lab4", LAB_DIRS["lab4"] / "01_Raw_Data/Data_Records/Lab4_InLab_Measured_Log_20261023.md", "实验4 现场实测日志（2026-10-23）"),
        ("lab5", LAB_DIRS["lab5"] / "课堂要求/陈汉理.txt", "实验5 老师课前群通知与器材提示（6.2V/5.1V 单稳管等）"),
    ]
    for idx, (ch_id, src_p, title) in enumerate(text_note_files, start=1):
        if not src_p.exists():
            continue
        safe_name = safe_ascii_name(src_p.name, prefix=f"{ch_id}_{idx:02d}")
        dst_rel = f"class-notes/{safe_name}"
        _, sz = copy_file(src_p, dst_rel)
        txt = src_p.read_text(encoding="utf-8", errors="replace").strip()
        # Index verbatim transcripts and notes into ppt_corpus as syllabus/class records for instant search!
        if txt:
            chunks = [c.strip() for c in re.split(r"\n{2,}", txt) if len(c.strip()) >= 12]
            for c_idx, ch_txt in enumerate(chunks[:60], start=1):
                ppt_corpus.append(
                    {
                        "id": f"cls-{ch_id}-{idx:02d}-{c_idx:02d}",
                        "sourceKind": "syllabus",
                        "docFile": src_p.name,
                        "materialUrl": f"materials/{dst_rel}",
                        "slideNum": c_idx,
                        "chapterId": ch_id,
                        "chapter": LAB_NAMES[ch_id],
                        "title": f"{title} · 第 {c_idx} 段",
                        "text": ch_txt[:900],
                    }
                )
        register(
            f"cls-note-{idx:02d}",
            "课堂录音与笔记",
            title,
            src_p.name,
            f"materials/{dst_rel}",
            src_p.suffix,
            sz,
            ch_id,
            True,
            "原始课堂转写、实测记录或操作指南文本，已纳入全站全文检索",
        )

    # Package remaining small Lab2 clips & Lab4 CSVs into clean downloadable archive bundles + individual CSVs
    lab4_csvs = sorted((LAB_DIRS["lab4"] / "01_Raw_Data/Data_Records").glob("*.csv"))
    for csv_p in lab4_csvs:
        dst_rel = f"raw-data/lab4/{csv_p.name}"
        _, sz = copy_file(csv_p, dst_rel)
        register(
            f"csv-lab4-{csv_p.stem}",
            "原始实测数据",
            f"实验4 实测数据表 · {csv_p.stem}",
            csv_p.name,
            f"materials/{dst_rel}",
            "csv",
            sz,
            "lab4",
            False,
            "实验4 现场硬件实测 CSV 原始记录表",
        )

    # ------------------------------------------------------------------
    # 5. Multisim 14.3 Simulation Circuits (.ms14), Figures, Netlists & Summaries
    # ------------------------------------------------------------------
    sim_dirs = {
        "lab1": LAB_DIRS["lab1"] / "03_Simulation",
        "lab2": LAB_DIRS["lab2"] / "03_Simulation",
        "lab3": LAB_DIRS["lab3"] / "03_Simulation",
        "lab4": LAB_DIRS["lab4"] / "03_Simulation",
        "lab5": LAB_DIRS["lab5"] / "Sim_Clean_20261220",
    }
    for ch_id, sdir in sim_dirs.items():
        if not sdir.exists():
            continue
        ms14_files = sorted(sdir.glob("*.ms14"))
        csv_files = sorted(list(sdir.glob("*_netlist.csv")) + list((sdir / "data").glob("*.csv") if (sdir / "data").exists() else []))
        json_files = sorted(list(sdir.glob("*.json")) + list((sdir / "data").glob("*.json") if (sdir / "data").exists() else []))
        xml_files = sorted((sdir / "data/xml").glob("*.xml")) if (sdir / "data/xml").exists() else []
        fig_files = sorted(list(sdir.glob("*.png")) + list((sdir / "figures").glob("*.png") if (sdir / "figures").exists() else []))

        # Copy EVERY .ms14 directly so each circuit is individually downloadable, AND create a 1-click lab bundle zip
        bundle_entries: list[tuple[Path, str]] = []
        for mp in ms14_files:
            dst_rel = f"multisim/{ch_id}/{mp.name}"
            _, sz = copy_file(mp, dst_rel)
            bundle_entries.append((mp, mp.name))
            register(
                f"ms14-{ch_id}-{mp.stem}",
                "Multisim 仿真工程",
                f"{LAB_NAMES[ch_id]} · {mp.stem}",
                mp.name,
                f"materials/{dst_rel}",
                "ms14",
                sz,
                ch_id,
                False,
                "NI Multisim 14.3 原生无导线交叉仿真电路工程，下载后可直接双击打开运行",
            )

        for cp in csv_files:
            copy_file(cp, f"sim-data/{ch_id}/{cp.name}")
            bundle_entries.append((cp, f"data/{cp.name}"))
        for jp in json_files:
            _, jsz = copy_file(jp, f"sim-data/{ch_id}/{jp.name}")
            bundle_entries.append((jp, f"data/{jp.name}"))
            register(
                f"simjson-{ch_id}-{jp.stem}",
                "Multisim 仿真工程",
                f"{LAB_NAMES[ch_id]} · 仿真汇总数据 ({jp.name})",
                jp.name,
                f"materials/sim-data/{ch_id}/{jp.name}",
                "json",
                jsz,
                ch_id,
                False,
                "自动化仿真提取的静态工作点、瞬态峰峰值与游标读数 JSON 汇总",
            )
        for xp in xml_files:
            bundle_entries.append((xp, f"xml/{xp.name}"))

        if bundle_entries:
            zpath = MAT_DIR / "multisim" / f"{ch_id}-multisim-full-pack.zip"
            zsz = zip_files(bundle_entries, zpath)
            register(
                f"ms14-pack-{ch_id}",
                "Multisim 仿真工程",
                f"{LAB_NAMES[ch_id]} · 仿真全集打包（{len(ms14_files)} 个 .ms14 + 网表/XML）",
                f"{ch_id}-multisim-full-pack.zip",
                f"materials/multisim/{ch_id}-multisim-full-pack.zip",
                "zip",
                zsz,
                ch_id,
                False,
                f"一键打包下载 {len(ms14_files)} 个 Multisim 工程、{len(csv_files)} 份网表、{len(json_files)} 份汇总 JSON 与 {len(xml_files)} 份 XML 备份",
            )

        # Copy EVERY simulation figure PNG directly (for inline use in questions + lightbox!) AND create an album PDF
        for fp in fig_files:
            dst_rel = f"sim-figures/{ch_id}/{fp.name}"
            _, fsz = copy_file(fp, dst_rel)
            register(
                f"simfig-{ch_id}-{fp.stem}",
                "仿真原理图与波形",
                f"{LAB_NAMES[ch_id]} · {fp.stem}",
                fp.name,
                f"materials/{dst_rel}",
                "png",
                fsz,
                ch_id,
                False,
                "Multisim 14.3 导出的高清白底原理图或示波器实测截图，支持点击放大预览",
            )
        if fig_files:
            album_pdf = MAT_DIR / "sim-figures" / f"{ch_id}-sim-figures-album.pdf"
            pages, asz = images_to_pdf(fig_files, album_pdf, max_dim=1700, jpeg_quality=85)
            register(
                f"simfig-album-{ch_id}",
                "仿真原理图与波形",
                f"{LAB_NAMES[ch_id]} · 仿真原理图与示波器图集 PDF（{pages} 页）",
                f"{ch_id}-sim-figures-album.pdf",
                f"materials/sim-figures/{ch_id}-sim-figures-album.pdf",
                "pdf",
                asz,
                ch_id,
                False,
                f"汇总 {pages} 张原理图与白底示波器截图，支持站内连翻预览",
                preview_pdf_url=f"materials/sim-figures/{ch_id}-sim-figures-album.pdf",
                pages=pages,
            )

    # ------------------------------------------------------------------
    # 6. Hardware Lab Bench Photos (Labs 1–4)
    # ------------------------------------------------------------------
    for ch_id in ("lab1", "lab2", "lab3", "lab4"):
        pdir = LAB_DIRS[ch_id] / "01_Raw_Data/Photos"
        if not pdir.exists():
            continue
        viewable_imgs = sorted([p for p in pdir.iterdir() if p.is_file() and p.suffix.lower() in (".jpg", ".jpeg", ".png")])
        heic_imgs = sorted([p for p in pdir.iterdir() if p.is_file() and p.suffix.lower() == ".heic"])
        for idx, ip in enumerate(viewable_imgs, start=1):
            safe_fn = safe_ascii_name(ip.name, prefix=f"{ch_id}_p{idx:02d}")
            dst_rel = f"photos/{ch_id}/{safe_fn}"
            _, isz = copy_file(ip, dst_rel)
            register(
                f"photo-{ch_id}-{idx:02d}",
                "硬件实拍波形与板图",
                f"{LAB_NAMES[ch_id]} 实拍 {idx:02d} · {ip.stem}",
                ip.name,
                f"materials/{dst_rel}",
                ip.suffix,
                isz,
                ch_id,
                False,
                "实验室现场 Tektronix TBS1102C 示波器、万用表或实验板实拍原图",
            )
        if viewable_imgs:
            album_pdf = MAT_DIR / "photos" / f"{ch_id}-hardware-photos.pdf"
            pages, asz = images_to_pdf(viewable_imgs, album_pdf, max_dim=1600, jpeg_quality=80)
            register(
                f"photo-album-{ch_id}",
                "硬件实拍波形与板图",
                f"{LAB_NAMES[ch_id]} · 硬件实拍合集 PDF（{pages} 张）",
                f"{ch_id}-hardware-photos.pdf",
                f"materials/photos/{ch_id}-hardware-photos.pdf",
                "pdf",
                asz,
                ch_id,
                False,
                "全部现场实拍示波器与板面照片合集，支持站内翻页查看",
                preview_pdf_url=f"materials/photos/{ch_id}-hardware-photos.pdf",
                pages=pages,
            )
        if heic_imgs:
            hz = MAT_DIR / "photos" / f"{ch_id}-raw-heic-originals.zip"
            hsz = zip_files([(h, h.name) for h in heic_imgs], hz)
            register(
                f"photo-heic-{ch_id}",
                "硬件实拍波形与板图",
                f"{LAB_NAMES[ch_id]} · 原始 HEIC 照片备份（{len(heic_imgs)} 张）",
                f"{ch_id}-raw-heic-originals.zip",
                f"materials/photos/{ch_id}-raw-heic-originals.zip",
                "zip",
                hsz,
                ch_id,
                False,
                "未经转码的原始 HEIC 现场照片无损存档",
            )

    # ------------------------------------------------------------------
    # 7. Report Template + Transcribed Textbooks (.docx -> textbook-corpus.json)
    # ------------------------------------------------------------------
    tpl_dir = SRC_ROOT / "00_Course_Resources/Report_Template"
    if tpl_dir.exists():
        for tp in sorted(tpl_dir.iterdir()):
            if tp.is_file():
                safe_fn = safe_ascii_name(tp.name)
                dst_rel = f"template/{safe_fn}"
                dst, tsz = copy_file(tp, dst_rel)
                prev = f"materials/{dst_rel}" if tp.suffix.lower() == ".pdf" else None
                pages = None
                if tp.suffix.lower() == ".pdf":
                    d = fitz.open(str(dst))
                    pages = len(d)
                    d.close()
                register(
                    f"tpl-{tp.stem[:20]}-{tp.suffix.lstrip('.')}",
                    "报告模板与教材",
                    f"广工模电实验报告模板 · {tp.suffix.lstrip('.').upper()}",
                    tp.name,
                    f"materials/{dst_rel}",
                    tp.suffix,
                    tsz,
                    "general",
                    False,
                    "广东工业大学官方电路/模拟电子技术实验报告模板原件",
                    preview_pdf_url=prev,
                    pages=pages,
                )

    tb_dir = SRC_ROOT / "00_Course_Resources/Textbooks/Transcribed"
    tb_counter = 0
    if tb_dir.exists():
        tb_map = [
            ("Book1_电工电子技术实验与实训报告.docx", "Book1_Lab_Report_Workbook.docx", "教材1 · 电工电子技术实验与实训报告（转写全文 Word）"),
            ("Book2_电工与电子技术实验教程_修订版_Part1_上册.docx", "Book2_Lab_Textbook_Part1.docx", "教材2 · 电工与电子技术实验教程（修订版 · 上册 Word）"),
            ("Book2_电工与电子技术实验教程_修订版_Part2_中册.docx", "Book2_Lab_Textbook_Part2.docx", "教材2 · 电工与电子技术实验教程（修订版 · 中册 Word）"),
            ("Book2_电工与电子技术实验教程_修订版_Part3_下册.docx", "Book2_Lab_Textbook_Part3.docx", "教材2 · 电工与电子技术实验教程（修订版 · 下册 Word）"),
        ]
        for orig_fn, ascii_fn, title in tb_map:
            src_p = tb_dir / orig_fn
            if not src_p.exists():
                continue
            dst_rel = f"textbook/{ascii_fn}"
            _, tsz = copy_file(src_p, dst_rel)
            tb_counter = extract_docx_textbook(src_p, ascii_fn, textbook_corpus, tb_counter)
            register(
                f"tb-{Path(ascii_fn).stem}",
                "报告模板与教材",
                title,
                orig_fn,
                f"materials/{dst_rel}",
                "docx",
                tsz,
                "general",
                True,
                "教材全文转写 Word 原件，全部段落与表格已建立站内全文检索索引",
            )

    # ------------------------------------------------------------------
    # 8. Convert ALL 371 Raw HEIC Textbook Scans into 4 Viewable PDF Volumes
    # ------------------------------------------------------------------
    raw_scans_dir = SRC_ROOT / "00_Course_Resources/Textbooks/Raw_Scans"
    if raw_scans_dir.exists():
        all_heics = sorted(raw_scans_dir.glob("*.HEIC"))
        print(f"Found {len(all_heics)} HEIC raw textbook scans; compiling into 4 viewable PDF volumes...")
        chunk_size = (len(all_heics) + 3) // 4
        for vol_idx in range(4):
            chunk = all_heics[vol_idx * chunk_size : (vol_idx + 1) * chunk_size]
            if not chunk:
                continue
            pdf_name = f"textbook-raw-scans-vol{vol_idx + 1}.pdf"
            out_pdf = MAT_DIR / "textbook-scans" / pdf_name
            pages, vsz = images_to_pdf(chunk, out_pdf, max_dim=1350, jpeg_quality=72)
            print(f"  Volume {vol_idx + 1}: {pages} pages -> {fmt_size(vsz)}")
            register(
                f"tb-raw-scan-vol{vol_idx + 1}",
                "教材原书扫描合集",
                f"实验教材原书高清扫描 · 第 {vol_idx + 1} 卷（共 {pages} 页，{chunk[0].stem}–{chunk[-1].stem}）",
                pdf_name,
                f"materials/textbook-scans/{pdf_name}",
                "pdf",
                vsz,
                "general",
                False,
                f"由本地 {pages} 张原书 HEIC 实拍页无裁切转换合成的跨平台 PDF，可在电脑与手机浏览器内直接翻阅",
                preview_pdf_url=f"materials/textbook-scans/{pdf_name}",
                pages=pages,
            )

    # ------------------------------------------------------------------
    # Write JSON outputs
    # ------------------------------------------------------------------
    total_bytes = sum(f["sizeBytes"] for f in manifest_files)
    manifest = {
        "totalFiles": len(manifest_files),
        "totalSizeMB": round(total_bytes / (1024 * 1024), 2),
        "pptSlidesIndexed": len(ppt_corpus),
        "textbookParagraphsIndexed": len(textbook_corpus),
        "syllabusLinesIndexed": sum(1 for r in ppt_corpus if r["sourceKind"] == "syllabus"),
        "notesPagesIndexed": len(notes_corpus),
        "deckCounts": deck_counts,
        "files": manifest_files,
    }

    (PUB_DIR / "materials-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (PUB_DIR / "textbook-corpus.json").write_text(json.dumps(textbook_corpus, ensure_ascii=False), encoding="utf-8")
    (PUB_DIR / "ppt-corpus.json").write_text(json.dumps(ppt_corpus, ensure_ascii=False), encoding="utf-8")
    (PUB_DIR / "notes-corpus.json").write_text(json.dumps(notes_corpus, ensure_ascii=False), encoding="utf-8")

    # Compute true disk usage of public/materials
    disk_bytes = sum(p.stat().st_size for p in MAT_DIR.rglob("*") if p.is_file())
    print(
        f"DONE! Manifest files={manifest['totalFiles']}, manifestSize={manifest['totalSizeMB']} MB, "
        f"diskMaterials={disk_bytes / (1024 * 1024):.2f} MB, textbookParas={len(textbook_corpus)}, "
        f"pptSlides={len(ppt_corpus)}, notesPages={len(notes_corpus)}"
    )


if __name__ == "__main__":
    main()
