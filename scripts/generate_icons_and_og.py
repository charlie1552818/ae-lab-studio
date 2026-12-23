"""Generate PNG app icons (180, 192, 512) from public/favicon.svg and a matching 1200x630 OG preview."""
from pathlib import Path
import fitz
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\Charl\.gemini\antigravity\scratch\ae-lab-studio")
SVG_PATH = ROOT / "public" / "favicon.svg"
ICONS_DIR = ROOT / "public" / "icons"
OG_PATH = ROOT / "public" / "og-preview.png"


def render_svg_png(svg_path: Path, size: int, out_path: Path) -> None:
    doc = fitz.open(str(svg_path))
    page = doc[0]
    rect = page.rect
    scale = size / max(rect.width, rect.height)
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    if img.size != (size, size):
        img = img.resize((size, size), Image.Resampling.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", optimize=True)
    doc.close()


def load_font(candidates: list[str], size: int):
    for p in candidates:
        fp = Path(p)
        if fp.exists():
            return ImageFont.truetype(str(fp), size=size)
    return ImageFont.load_default()


def build_og_preview() -> None:
    w, h = 1200, 630
    bg = (255, 246, 230)      # #FFF6E6 Suncoast warm cream
    paper = (248, 245, 238)   # #F8F5EE
    ink = (28, 27, 24)        # #1C1B18
    muted = (92, 86, 76)
    teal = (20, 130, 154)     # #14829A
    amber = (212, 130, 26)

    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    # Outer architectural frame
    draw.rectangle([28, 28, w - 28, h - 28], fill=paper, outline=ink, width=4)
    # Top accent bar
    draw.rectangle([28, 28, w - 28, 42], fill=ink)

    # Paste crisp 148x148 icon
    icon_img = Image.open(ICONS_DIR / "icon-512.png").resize((136, 136), Image.Resampling.LANCZOS)
    img.paste(icon_img, (76, 92))

    zh_bold = [
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\msyh.ttc",
    ]
    zh_reg = [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simsun.ttc",
    ]
    mono = [
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
    ]

    f_kicker = load_font(mono, 20)
    f_title = load_font(zh_bold, 58)
    f_sub = load_font(zh_reg, 26)
    f_card_num = load_font(mono, 34)
    f_card_lbl = load_font(zh_reg, 18)
    f_foot = load_font(zh_reg, 20)

    draw.text((244, 96), "GDUT  ANALOG  ELECTRONICS  LAB  STUDIO", fill=teal, font=f_kicker)
    draw.text((242, 130), "模电实验工作台", fill=ink, font=f_title)
    draw.text(
        (244, 206),
        "实验 1–5 报告拆题训练 · 老师提问全收录 · Multisim 仿真与原始资料库",
        fill=muted,
        font=f_sub,
    )

    # Horizontal divider
    draw.line([(76, 272), (w - 76, 272)], fill=ink, width=2)

    # 4 KPI sharp boxes with explicit 2-line descriptions
    stats = [
        ("5", "大核心实验", "共射 · 两级 · 差动", "负反馈 · 运放"),
        ("190+", "拆解练习题", "报告撰写拆题", "老师原话提问"),
        ("51", "Multisim 工程", "无交叉原理图", "示波器实测波形"),
        ("100%", "本地资料归档", "报告 · 课件", "录音转写 · 教材扫描"),
    ]
    box_w = 246
    gap = 20
    start_x = 76
    top_y = 308
    box_h = 186
    for i, (num, label, line1, line2) in enumerate(stats):
        x0 = start_x + i * (box_w + gap)
        x1 = x0 + box_w
        draw.rectangle([x0, top_y, x1, top_y + box_h], fill=(255, 255, 255), outline=ink, width=3)
        accent_col = teal if i % 2 == 0 else amber
        draw.rectangle([x0, top_y, x1, top_y + 10], fill=accent_col)
        draw.text((x0 + 18, top_y + 26), num, fill=ink, font=f_card_num)
        draw.text((x0 + 18, top_y + 76), label, fill=ink, font=f_sub)
        draw.text((x0 + 18, top_y + 122), line1, fill=muted, font=f_card_lbl)
        draw.text((x0 + 18, top_y + 148), line2, fill=muted, font=f_card_lbl)

    draw.text(
        (76, 536),
        "charlie1552818.github.io/ae-lab-studio   |   按题一键纯题截图 · 思维导图 · PDF 在线预览",
        fill=muted,
        font=f_foot,
    )

    img.save(OG_PATH, format="PNG", optimize=True)


if __name__ == "__main__":
    render_svg_png(SVG_PATH, 512, ICONS_DIR / "icon-512.png")
    render_svg_png(SVG_PATH, 192, ICONS_DIR / "icon-192.png")
    render_svg_png(SVG_PATH, 180, ICONS_DIR / "apple-touch-icon.png")
    build_og_preview()
    print("Generated icons & og-preview successfully.")
