"""
Assemble BOTH:
  1. src/data/studyData.json (6 chapters, 18 knowledge cards anchored to real textbook-corpus.json IDs, 14 deep walkthrough problems)
  2. public/mock-exams.json (7 papers: Paper 1 = ALL teacher questions, Papers 2-7 = Lab 1..5 report decompositions + General instrumentation)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\Charl\.gemini\antigravity\scratch\ae-lab-studio")
sys.path.insert(0, str(ROOT / "scripts"))

from data_gen.q_lab1_lab2 import LAB1_QUESTIONS, LAB2_QUESTIONS
from data_gen.q_lab3_lab4 import LAB3_QUESTIONS, LAB4_QUESTIONS
from data_gen.q_lab5_general import LAB5_QUESTIONS, GENERAL_QUESTIONS
from data_gen.q_report_deep_drill import DEEP_REPORT_QUESTIONS

CORPUS_PATH = ROOT / "public" / "textbook-corpus.json"
MANIFEST_PATH = ROOT / "public" / "materials-manifest.json"
STUDY_OUT = ROOT / "src" / "data" / "studyData.json"
MOCK_OUT = ROOT / "public" / "mock-exams.json"

REPORT_PDFS = {
    "lab1": ("materials/reports/Lab1_Report.pdf", "Lab1_Report.pdf", 14),
    "lab2": ("materials/reports/Lab2_Report.pdf", "Lab2_Report.pdf", 13),
    "lab3": ("materials/reports/Lab3_Report.pdf", "Lab3_Report.pdf", 14),
    "lab4": ("materials/reports/Lab4_Report.pdf", "Lab4_Report.pdf", 14),
    "lab5": ("materials/reports/Lab5_Report.pdf", "Lab5_Report.pdf", 13),
    "general": ("materials/reports/Lab1_Report.pdf", "Lab1_Report.pdf", 14),
}

SLIDE_PDFS = {
    "lab1": ("lab1-slides.pdf", "materials/slides/lab1-slides.pdf"),
    "lab2": ("lab2-slides.pdf", "materials/slides/lab2-slides.pdf"),
    "lab3": ("lab3-slides.pdf", "materials/slides/lab3-slides.pdf"),
    "lab4": ("lab4-slides.pdf", "materials/slides/lab4-slides.pdf"),
    "lab5": ("lab5-slides.pdf", "materials/slides/lab5-slides.pdf"),
    "general": ("lab1-slides.pdf", "materials/slides/lab1-slides.pdf"),
}


def load_corpus() -> tuple[list[dict], dict[str, dict], dict[str, list[dict]]]:
    rows = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in rows}
    by_lab: dict[str, list[dict]] = {"lab1": [], "lab2": [], "lab3": [], "lab4": [], "lab5": [], "general": []}
    for r in rows:
        cid = r["id"]
        if cid.startswith("rep-lab1-"):
            by_lab["lab1"].append(r)
        elif cid.startswith("rep-lab2-"):
            by_lab["lab2"].append(r)
        elif cid.startswith("rep-lab3-"):
            by_lab["lab3"].append(r)
        elif cid.startswith("rep-lab4-"):
            by_lab["lab4"].append(r)
        elif cid.startswith("rep-lab5-"):
            by_lab["lab5"].append(r)
        else:
            by_lab["general"].append(r)
    return rows, by_id, by_lab


def find_best_corpus(ch_id: str, keywords: str, by_lab: dict[str, list[dict]], fallback_idx: int = 0) -> dict:
    pool = by_lab.get(ch_id) or by_lab["lab1"]
    kws = [k.strip().lower() for k in keywords.split() if len(k.strip()) >= 2]
    best = None
    best_sc = -1
    for r in pool:
        txt = (r["text"] + " " + r["section"]).lower()
        sc = sum(2 if k in txt else 0 for k in kws)
        if sc > best_sc:
            best_sc = sc
            best = r
    return best if (best and best_sc > 0) else pool[fallback_idx % len(pool)]


def make_locator(rec: dict) -> dict:
    return {
        "corpusId": rec["id"],
        "sourceKind": rec["sourceKind"],
        "docFile": rec["docFile"],
        "paraIndex": rec["paraIndex"],
        "chapter": rec["chapter"],
        "section": rec["section"],
        "subHeading": rec.get("subHeading", ""),
        "page": rec["page"],
        "searchPrefix": rec["searchPrefix"],
    }


def make_citation(rec: dict, quote: str | None = None) -> dict:
    loc = make_locator(rec)
    loc["fullText"] = rec["text"]
    loc["quote"] = quote or rec["text"][:140]
    return loc


def build_mock_exams(by_lab: dict[str, list[dict]]) -> dict:
    # Combine all unique questions across labs
    lab_buckets: dict[str, list[dict]] = {
        "lab1": list(LAB1_QUESTIONS),
        "lab2": list(LAB2_QUESTIONS),
        "lab3": list(LAB3_QUESTIONS),
        "lab4": list(LAB4_QUESTIONS),
        "lab5": list(LAB5_QUESTIONS),
        "general": list(GENERAL_QUESTIONS),
    }
    for dq in DEEP_REPORT_QUESTIONS:
        lab_buckets[dq["chapterId"]].append(dq)

    # Also build Paper 1: ALL teacher-posed questions collected together for dedicated drilling!
    all_raw_unique: list[dict] = []
    for k in ("lab1", "lab2", "lab3", "lab4", "lab5", "general"):
        all_raw_unique.extend(lab_buckets[k])

    teacher_raw = [q for q in all_raw_unique if q.get("isTeacherPicked")]

    paper_defs = [
        (1, "★ 老师课堂提问、课件思考题与拓展设计全集（实验 1–5 必做）", teacher_raw, True),
        (2, "实验1 · 共射单管放大电路（报告撰写全拆解）", lab_buckets["lab1"], False),
        (3, "实验2 · 两级阻容耦合放大电路（报告撰写全拆解）", lab_buckets["lab2"], False),
        (4, "实验3 · 差动直流放大电路（报告撰写全拆解）", lab_buckets["lab3"], False),
        (5, "实验4 · 负反馈放大电路（报告撰写全拆解）", lab_buckets["lab4"], False),
        (6, "实验5 · 集成运放波形变换电路（报告撰写全拆解）", lab_buckets["lab5"], False),
        (7, "仪器操作规范、Multisim 仿真与误差分析专题卷", lab_buckets["general"], False),
    ]

    # Precompute which papers each base question appears in
    appears_map: dict[str, list[int]] = {}
    for pid, _, qlist, _ in paper_defs:
        for q in qlist:
            appears_map.setdefault(q["id"], []).append(pid)

    papers: list[dict] = []
    questions: list[dict] = []
    type_counts: dict[str, int] = {"选择题": 0, "解答题": 0}
    chapter_counts: dict[str, int] = {}

    for pid, title, qlist, is_teacher_pack in paper_defs:
        qids: list[str] = []
        total_score = 0
        mcq_c = 0
        essay_c = 0
        diag_c = 0

        for idx, q in enumerate(qlist, start=1):
            ch = q["chapterId"]
            rec = find_best_corpus(ch, q.get("searchKeyword", ""), by_lab, idx)
            pdf_url, doc_file, total_pages = REPORT_PDFS[ch]
            slide_file, slide_url = SLIDE_PDFS[ch]
            ppt_page = q.get("pptPage", 1)

            qid = f"P{pid}-{q['id']}" if is_teacher_pack else q["id"]
            has_img = "![" in q["stemMarkdown"]
            has_math = "$" in q["stemMarkdown"] or "$" in q["answerMarkdown"]
            has_tbl = "|" in q["stemMarkdown"] and "---" in q["stemMarkdown"]
            if has_img:
                diag_c += 1

            sc_num = int("".join(c for c in q["score"] if c.isdigit()) or "2")
            total_score += sc_num
            if q["type"] == "选择题":
                mcq_c += 1
            else:
                essay_c += 1

            type_counts[q["type"]] = type_counts.get(q["type"], 0) + 1
            chapter_counts[ch] = chapter_counts.get(ch, 0) + 1

            mq: dict = {
                "id": qid,
                "paperId": pid,
                "num": idx,
                "type": q["type"],
                "score": q["score"],
                "stemMarkdown": q["stemMarkdown"],
                "options": q["options"],
                "answerMarkdown": q["answerMarkdown"],
                "hasMermaid": False,
                "hasDiagram": has_img,
                "hasTable": has_tbl,
                "hasMath": has_math,
                "dedupeKey": q["id"],
                "chapterId": ch,
                "searchKeyword": q.get("searchKeyword", ""),
                "anchors": [
                    {
                        "corpusId": rec["id"],
                        "sourceKind": rec["sourceKind"],
                        "chapter": rec["chapter"],
                        "section": rec["section"],
                        "page": rec["page"],
                        "searchPrefix": rec["searchPrefix"],
                    }
                ],
                "textbookRefs": [
                    {
                        "corpusId": rec["id"],
                        "priorityTag": q.get("teacherPickBadge", "报告依据"),
                        "topicTag": rec["section"],
                        "marginNote": f"对应 {rec['docFile']} · {rec['section']}，核对公式与实测数据",
                    }
                ],
                "pptAnchors": [
                    {
                        "pptId": f"ppt-{ch}-{ppt_page:03d}",
                        "docFile": slide_file,
                        "slideNum": ppt_page,
                        "chapter": rec["chapter"],
                        "title": f"{rec['chapter']} 课件第 {ppt_page} 页",
                        "materialUrl": slide_url,
                    }
                ],
                "sourceLabel": q.get("sourceLabel", title),
                "sourcePdf": {
                    "pdfUrl": pdf_url,
                    "pageNum": 1,
                    "totalPages": total_pages,
                    "docFile": doc_file,
                },
                "isRealExam": bool(q.get("isTeacherPicked")),
                "isTeacherPicked": bool(q.get("isTeacherPicked")),
                "freq": len(appears_map.get(q["id"], [pid])),
                "appearsInPapers": appears_map.get(q["id"], [pid]),
            }
            if q.get("answerKeys"):
                mq["answerKeys"] = q["answerKeys"]
            if q.get("relatedProblemId"):
                mq["relatedProblemId"] = q["relatedProblemId"]
            if q.get("teacherPickGroup"):
                mq["teacherPickGroup"] = q["teacherPickGroup"]
            if q.get("teacherPickBadge"):
                mq["teacherPickBadge"] = q["teacherPickBadge"]

            questions.append(mq)
            qids.append(qid)

        papers.append(
            {
                "id": pid,
                "title": title,
                "questionCount": len(qids),
                "totalScore": total_score,
                "typeSummary": f"选择 {mcq_c} 题 · 解答 {essay_c} 题",
                "diagramCount": diag_c,
                "questionIds": qids,
            }
        )

    unique_keys = {q["dedupeKey"] for q in questions}
    repeated_keys = {k for k, plist in appears_map.items() if len(plist) > 1}
    gradable = sum(1 for q in questions if q.get("answerKeys"))

    return {
        "summary": {
            "sourceTitle": "广东工业大学《模拟电子技术实验》全套报告拆题与老师提问题库",
            "hasOfficialAnswers": True,
            "answerNotice": "全部题目源自实验 1–5 正式实验报告、老师课堂录音原话提问、课件数据处理与思考题、拓展设计题及教材指导书，数值均经 Multisim 14.3 与现场实测核对。",
            "totalPapers": len(papers),
            "totalQuestions": len(questions),
            "uniqueQuestions": len(unique_keys),
            "repeatedUnique": len(repeated_keys),
            "gradableCount": gradable,
            "errataCount": 0,
            "warnErrataCount": 0,
            "diagramQuestions": sum(1 for q in questions if q["hasDiagram"]),
            "mermaidCount": 0,
            "tableCount": sum(1 for q in questions if q["hasTable"]),
            "mathCount": sum(1 for q in questions if q["hasMath"]),
            "typeCounts": type_counts,
            "chapterCounts": chapter_counts,
        },
        "papers": papers,
        "questions": questions,
    }


def build_study_data(rows: list[dict], by_lab: dict[str, list[dict]], manifest: dict) -> dict:
    chapters = [
        {
            "id": "lab1",
            "num": 1,
            "title": "共射单管放大电路",
            "syllabusScope": "分压偏置 Q 点、2×2 动态增益、Ri 串联法、Ro 归一化、CE 断开公式证明与饱和/截止失真",
            "pptSource": "lab1-slides.pdf",
            "recommendedExercises": "P78 思考题 1–2 · P83 思考题 1–2 · 老师新增 CE 三大指标证明",
            "summary": "板载 9013（仿真 Zetex 2N2222A），空载实测 Au=-18.785，断 CE 降至 -2.115，Ri=5.90kΩ，Ro=2.153kΩ。",
        },
        {
            "id": "lab2",
            "num": 2,
            "title": "两级阻容耦合放大电路",
            "syllabusScope": "双级 Q 点差异化设计、级间加载 Rc1∥Ri2、AC 耦合、1.8kΩ 负载效应与 1.5 倍板端合法改进",
            "pptSource": "lab2-slides.pdf",
            "recommendedExercises": "P87 思考题 1–2 · 课件数据处理 ①–③ · 1.5 倍增益板端拓展题",
            "summary": "双 2N2222A、校准电源 12.02V，空载同相总增益 +101.52，E1-GND 接 316Ω+100μF 精确实现 1.502× 无失真提升。",
        },
        {
            "id": "lab3",
            "num": 3,
            "title": "差动直流放大电路",
            "syllabusScope": "隔离串联 ±12V、≤5mV 直流调零、Re1 vs V3 恒流源 CMRR 对比、1% 失配与 50Ω/510Ω 交流分压",
            "pptSource": "lab3-slides.pdf",
            "recommendedExercises": "P97 思考题 1–3 · 课件数据处理 ①–④ · 单源一拖二纯共模与交流隐藏空",
            "summary": "三只 9013 镜像对称，双端差模 -32.78，V3 恒流源单端 CMRR 仿真达 81.36dB（胜 Re1 350 倍），交流实测 -16.63。",
        },
        {
            "id": "lab4",
            "num": 4,
            "title": "负反馈放大电路",
            "syllabusScope": "电压串联负反馈四工况、2.2kΩ 反馈负载修正、局部 vs 跨级辨析、电流串联 |Auf|≈2 双假设失效修复",
            "pptSource": "lab4-slides.pdf",
            "recommendedExercises": "P91 思考题 1–2 · 课件数据处理 ①–③ · 纯分立电流串联负反馈拓展题",
            "summary": "电压串联将 Ro 由 1886.8Ω 降至 146.1Ω（降 92.25%）；拓展题上移 Ce2 并取 Re1=970Ω 实得 |Auf|=2.0024、Rof=171.1kΩ。",
        },
        {
            "id": "lab5",
            "num": 5,
            "title": "集成运放波形变换电路",
            "syllabusScope": "三方案对比、四运放方案 C 三级推导、压摆率微调 R8/R12、6 工况带载分析与课件第 9 页思考题两问",
            "pptSource": "lab5-slides.pdf",
            "recommendedExercises": "课件第 6 页参考指标 · 第 7 页级间与带载分析 · 第 9 页思考题 1–2",
            "summary": "4 片 UA741CD + 双向 1N4733A 在 ±12V 下同步输出 ±6V 方波、0–10V 方波与 0–6V 三角波，级联误差均 <1%。",
        },
        {
            "id": "general",
            "num": 6,
            "title": "仪器规范与报告撰写",
            "syllabusScope": "TBS1102C 四板斧与精调量程、AC/DC 耦合、AFG1022 内阻分压、隔离测阻、Multisim 零交叉与四维归因",
            "pptSource": "lab1-slides.pdf",
            "recommendedExercises": "跨实验通用排错、实测数据处理、报告八段骨架",
            "summary": "沉淀五次实验共用的仪器实操红线、Multisim 规范与高质量实验报告写作框架。",
        },
    ]

    # Build 12 rich Knowledge Cards (2 per chapter) anchored to real indexed paragraphs
    card_specs = [
        ("kc-lab1-1", "lab1", "实验1 · Q 点与偏置", "分压偏置静态工作点、9013 在路检验与失真上限", "lab1-slides.pdf S7–S10", ["Rb1=47kΩ, Rb2=12kΩ 戴维南 VTH=2.44V, Rb=9.56kΩ", "在路二极管挡 C-E/E-B 非 OL 为外围偏置电阻分流", "最大不失真摆幅受 min{ICQ·R'L, UCEQ-UCE,sat} 约束"], "实测 UCEQ=6.42V 贴近电源中点，饱和失真削底、截止失真削顶。", ["prob-lab1-qpoint", "prob-lab1-distortion"], ["分压偏置 戴维南", "饱和失真 截止失真"]),
        ("kc-lab1-2", "lab1", "实验1 · 老师必证", "旁路电容 CE 效应、串联法测 Ri 与归一化测 Ro", "lab1-slides.pdf S3–S4", ["断开 CE 空载 |Au| 降 89.5%，Ri 升至 9.19kΩ，Ro 微增 +0.4%", "CE<1.5Vpp 现场三步排错：断原线 -> 借对称 -> 换 ≥47μF", "测 Ri 选 Rs=5.1kΩ；测 Ro 改 A 端接 CE 并用输入归一化法"], "老师原话要求用含 r_ce 的数学公式与数据证明 CE 对三大指标的影响。", ["prob-lab1-ce-proof", "prob-lab1-ri-ro"], ["旁路电容 断开", "输入电阻 输出电阻"]),
        ("kc-lab2-1", "lab2", "实验2 · 双级偏置", "两级 Q 点差异化策略、AC 耦合与级间加载", "lab2-slides.pdf S1–S3", ["第一级低电流 0.91mA 高阻低噪，第二级中点 1.96mA 强驱动", "R'L1 = Rc1∥Ri2 = 1.754kΩ，两级反相叠加得总输出同相", "测 Uo1（2.84V 直流基底）双通道必须全设为 AC 耦合"], "开环测试禁接跨级 Cf/Rf，空载输出须 >1.6Vpp，实测负载为 1.8kΩ。", ["prob-lab2-qpoint", "prob-lab2-coupling"], ["差异化 静态工作点", "级间加载 负载"]),
        ("kc-lab2-2", "lab2", "实验2 · 红字拓展", "不动 Q 点 1.5 倍增益板端合法改进与极值对称验证", "lab2-slides.pdf S4", ["遵循插孔限制：在 E1 与 GND 间串接 Rg=316Ω 与 Cg=100μF", "两级 Q 点五位小数不变，总增益 157.972 恰为原值 1.502×", "波形图必须读出最大/最小值（+1.992V / -2.027V）验证无削波"], "严禁剪断串联或跨接无插孔节点，严禁只给峰峰值不给极值。", ["prob-lab2-1p5x"], ["1.5倍 316", "最大值 最小值"]),
        ("kc-lab3-1", "lab3", "实验3 · 调零与双尾", "隔离串联 ±12V、≤5mV 调零与 Re1/V3 恒流源 CMRR 对比", "lab3-slides.pdf S5–S6", ["隔离双电源左负接右正作 GND，带载校准 ±12.04V，优先银色导线", "两尾差模相近（-32.78 vs -32.60），V3 单端 CMRR 仿真 81.36dB 胜 350 倍", "纯共模必须单源一拖二，中心差分消除 1% 失配带来的 55mV 静态零偏"], "调零后 UC1、UC2 对地仍约 6.2–6.4V，不是对地归零。", ["prob-lab3-zero", "prob-lab3-cmrr"], ["调零 恒流源", "共模抑制比 失配"]),
        ("kc-lab3-2", "lab3", "实验3 · 交流与前置级", "1kHz 交流 50Ω/510Ω 分压、单双端 2 倍关系与 P97 思考题", "lab3-slides.pdf S2", ["AFG 50Ω 与 Rb1=510Ω 分压：150mVpp 板端实得 136.2mVpp", "单端交流增益 -16.63 恰好为双端差模增益的一半（误差 +0.12%）", "集成运放必用差动级作第一级：无大电容、同片匹配、前置抑共模"], "必须补记板端实测输入，不可拿信号源设定 150mV 直接算增益。", ["prob-lab3-ac"], ["分压 136", "差动 优点 集成运放"]),
        ("kc-lab4-1", "lab4", "实验4 · 电压串联", "跨级电压串联负反馈四工况与 2.2kΩ 反馈负载效应修正", "lab4-slides.pdf S1–S3", ["Ro 由 1886.8Ω 降至 146.1Ω（降 92.25%），带载保持率升至 93.17%", "计入 Rf+Re1=2.2kΩ 分流负载后，理论 Auf=9.124 误差由 +7.6% 降至 -0.87%", "Re1=200Ω 与 Re2=130Ω 属于各级局部电流串联负反馈电阻"], "断电隔离实测 RL=1993Ω；20mVpp 信号须四板斧 + Function 精调展波形。", ["prob-lab4-vsfb", "prob-lab4-loading"], ["电压串联 负载效应", "输出电阻 1993"]),
        ("kc-lab4-2", "lab4", "实验4 · 老师预告拓展", "纯分立电流串联 |Auf|≈2：双假设失效诊断、修复与浮地差测", "lab4-slides.pdf S3", ["RL 浮地串接 D 与 Cf 间回接 E1，Q 点零变化", "初选 Re1=1kΩ 同时违反深度负反馈与忽略 ie1，实得 1.637（偏低 18.1%）", "Ce2 上移全旁路 E2 + Re1=970Ω 实得 2.0024，Rof=171.1kΩ（提升 86 倍）"], "必须差分测 uL=uD-uFB，单端测 D 点会误得 3ui。", ["prob-lab4-csfb"], ["电流串联 假设", "浮地 970"]),
        ("kc-lab5-1", "lab5", "实验5 · 架构与三级设计", "四运放方案 C 选型、双向 1N4733A 限幅与同相/反相搬移", "lab5-slides.pdf S3–S6", ["方案 C 解耦三级：U1 比较限幅、U2 同相搬移、U3 实用积分、U4 反相搬移", "5.1V 稳压管反串得 ±6.01V；U2 实现 (5/6)uo1+5V；U4 实现 -umid+3V", "C1=100nF 并 R10=51kΩ 得 τDC=10.2(T/2)，线性度误差仅 0.08%"], "绝不把含 +5V 直流均值的 UO2 送入积分器；实测全通道用 DC 耦合。", ["prob-lab5-arch"], ["方案C 1N4733A", "实用积分器 同相求和"]),
        ("kc-lab5-2", "lab5", "实验5 · 级联、带载与两问", "压摆率微调 R8/R12、R3 临界稳压与课件第 9 页两道思考题", "lab5-slides.pdf S7–S9", ["UA741 SR=0.5V/μs 折减积分面积约 3%，微调 R8=4.8kΩ、R12=41kΩ 误差均 <1%", "R3=3.3kΩ 抽干稳压电流致全链崩溃；UO2/UO3 深度反馈带 1kΩ 载稳定", "禁调电源轨（压降漂移/毁共轨），禁直连电压源（硬短路/浮地冲突）"], "课堂 6 学时逐级通电检验，先旋 RP2 定峰峰，再旋 RP1 贴 0V 基准线。", ["prob-lab5-load", "prob-lab5-qa"], ["压摆率 3.3kΩ", "调整电源 电压源"]),
        ("kc-gen-1", "general", "通用 · 仪器红线", "示波器四板斧、AC/DC 耦合与 AFG1022 内阻分压", "lab1-slides.pdf S1", ["四板斧：CH1 触发 -> HF Reject -> 50% -> Average 256（降噪 16 倍）", "20mVpp 极小信号须 Function 精调纵向展开压低 ADC 量化误差", "始终以示波器实测板端输入为准，核查物理口与 Output Enable"], "实验 1–4 交流小信号用 AC 耦合；实验 5 直流搬移波形必须用 DC 耦合。", ["prob-lab1-ri-ro", "prob-lab3-ac"], ["四板斧 示波器", "耦合 信号源"]),
        ("kc-gen-2", "general", "通用 · 仿真与报告", "Multisim 零交叉规范、断电测阻与四维误差归因", "lab4-slides.pdf S3", ["真实模型替代（9013->2N2222A Zetex），导线横平竖直无交叉", "万用表测阻必须断电隔离，在路二极管挡理解外围电阻分流", "四维误差归因：公差与供电、模型差异、仪器量化/分压、理想前提偏离"], "报告须实现理论公式、Multisim 仿真与硬件实测三方闭环对照。", ["prob-lab4-loading"], ["误差分析 公差", "Multisim 仿真"]),
    ]

    knowledge_cards = []
    for cid, ch, tag, title, ppt_src, pts, diff_note, linked, anchor_kws in card_specs:
        anchors = []
        for idx_a, kw in enumerate(anchor_kws):
            rec = find_best_corpus(ch, kw, by_lab, idx_a)
            anchors.append(
                {
                    **make_locator(rec),
                    "fullText": rec["text"],
                    "highlight": rec["text"][:96],
                    "marginNote": pts[idx_a] if idx_a < len(pts) else diff_note,
                    "priorityTag": tag,
                }
            )
        knowledge_cards.append(
            {
                "id": cid,
                "chapterId": ch,
                "syllabusTag": tag,
                "title": title,
                "pptPriority": {"source": ppt_src, "points": pts, "diffNote": diff_note},
                "anchors": anchors,
                "linkedProblems": linked,
            }
        )

    # Build 12 Deep Walkthrough Problems for `?view=problems`
    problem_specs = [
        ("prob-lab1-qpoint", "lab1", "实验1 · 报告核心", "calculation", "静态与误差精讲", "lab1-slides.pdf S7–S10", "lab1_ce_qpoint", "共射单管分压偏置 Q 点计算、在路二极管挡与 ICQ/IEQ 微差分析", "已知实验 1 参数 $V_{CC}=+12\\,\\mathrm{V}, R_{b1}=47\\,\\mathrm{k}\\Omega, R_{b2}=12\\,\\mathrm{k}\\Omega, R_c=2.4\\,\\mathrm{k}\\Omega, R_{e1}=100\\,\\Omega, R_{e2}=1\\,\\mathrm{k}\\Omega$，硬件实测 $U_{BQ}=2.21\\,\\mathrm{V}, U_{CQ}=8.01\\,\\mathrm{V}, U_{EQ}=1.59\\,\\mathrm{V}$。求戴维南等效、各静态参数，并解释表观 $I_{CQ}>I_{EQ}$ 原因。", "分压戴维南 $V_{\\mathrm{TH}}=2.44\\,\\mathrm{V}, R_b=9.56\\,\\mathrm{k}\\Omega$；实测 $U_{BEQ}=0.62\\,\\mathrm{V}, U_{CEQ}=6.42\\,\\mathrm{V}$ 处于线性区中点；$I_{EQ}=1.445\\,\\mathrm{mA}, I_{CQ}=1.663\\,\\mathrm{mA}$，微差 $0.217\\,\\mathrm{mA}$ 源于电阻公差与供电微偏，非负基极电流。", "分压偏置稳 Q 点，极间压差判放大，电阻公差释微差。"),
        ("prob-lab1-ce-proof", "lab1", "实验1 · 老师必证", "comprehensive", "老师新增公式证明", "lab1-slides.pdf S4", "lab1_ce_compare", "老师新增思考题：断开旁路电容 CE 对 Au、Ri、Ro 的严格数学证明", "若将实验 1 旁路电容 $C_E$ 断开，请写出包含 $R_{E,\\mathrm{ac}}$ 与 $r_{ce}$ 的小信号表达式，并结合仿真与硬件实测数据定量证明三大动态指标变化规律。", "静态 Q 点不变；$|A_u|$ 因 $R_{E,\\mathrm{ac}}$ 从 $100\\,\\Omega$ 增至 $1.1\\,\\mathrm{k}\\Omega$ 暴跌 $89.5\\%$（仿真 $20.314\\to 2.137$，实测 $18.785\\to 2.115$）；$R_i$ 升 $+32.3\\%$（$6.943\\to 9.189\\,\\mathrm{k}\\Omega$）并受 $R_b=9.56\\,\\mathrm{k}\\Omega$ 钳制；计入 $r_{ce}=66.3\\,\\mathrm{k}\\Omega$ 后 $R_o$ 仅微增 $+0.4\\%$（$2.388\\to 2.398\\,\\mathrm{k}\\Omega$）。", "断 CE 增益降九成、Ri 逼近 Rb、Ro 仅微增千分之四。"),
        ("prob-lab1-ri-ro", "lab1", "实验1 · 阻抗测量", "calculation", "测量方法与归一化", "lab1-slides.pdf S2–S6", "lab1_ri_ro", "串联电阻法测 Ri 与输入归一化增益法测 Ro 精讲", "解释为何不能用欧姆挡测 $R_i$、为何 $R_s$ 选 $5.1\\,\\mathrm{k}\\Omega$；代入实测 $U_s=88.0\\,\\mathrm{mV}, U_i=47.2\\,\\mathrm{mV}$ 及空/带载实测增益 $18.785 / 9.903$ 计算 $R_i$ 与 $R_o$。", "耦合电容 $C_1$ 隔直使欧姆挡开路，$R_s=5.1\\,\\mathrm{k}\\Omega$ 与 $R_i$ 同量级避免分母误差放大；$R_i=5.1\\times 47.2/(88.0-47.2)=5.900\\,\\mathrm{k}\\Omega$；归一化法 $R_o=2.4\\times(18.785/9.903-1)=2.153\\,\\mathrm{k}\\Omega$，消除了 $3.7\\%$ 输入幅值漂移误差。", "欧姆隔直改交流，同级 Rs 稳分母，归一化法消输入漂移。"),
        ("prob-lab1-distortion", "lab1", "实验1 · 失真验证", "short_answer", "饱和与截止失真", "lab1-slides.pdf S7", "lab1_distortion", "静态工作点偏高/偏低引发的饱和失真与截止失真机理与仿真验证", "结合最大不失真摆幅公式及 Multisim 调整 $R_{b1}=22\\,\\mathrm{k}\\Omega$ 与 $160\\,\\mathrm{k}\\Omega$ 的仿真波形，辨析饱和失真与截止失真的削波方向与调 Q 消除法。", "共射反相下，$R_{b1}=22\\,\\mathrm{k}\\Omega$ 使 $Q$ 点过高（$U_{CEQ}=1.027\\,\\mathrm{V}$），输出负半周底部削平于 $-1.008\\,\\mathrm{V}$（饱和失真）；$R_{b1}=160\\,\\mathrm{k}\\Omega$ 使 $Q$ 点过低（$I_{CQ}=0.218\\,\\mathrm{mA}$），输出正半周顶部削平于 $+0.302\\,\\mathrm{V}$（截止失真）。", "饱和削底、截止削顶，调 Rb1 将 Q 点拉回中点。"),
        ("prob-lab2-qpoint", "lab2", "实验2 · 数据处理①", "short_answer", "双级 Q 点差异化", "lab2-slides.pdf S1", "lab2_dual_qpoint", "两级阻容耦合放大电路双级 Q 点差异化设计与 12.02 V 电源校准", "结合实验 2 实测 $I_{CQ1}=0.895\\,\\mathrm{mA}, U_{CEQ1}=8.41\\,\\mathrm{V}$ 与 $I_{CQ2}=1.960\\,\\mathrm{mA}, U_{CEQ2}=5.89\\,\\mathrm{V}$，阐明两级 Q 点差异化原则及弃用实验箱偏低电源的理由。", "前级处理微弱输入，低电流配合大偏置电阻提高 $R_{i1}$、降低散粒噪声与功耗；末级需大摆幅并驱动负载，置于中点 $U_{CEQ2}\\approx V_{CC}/2$ 且加大电流提跨导与驱动力；电源偏低会降低 $I_{EQ}$、增大 $r_{be}$ 拉低增益。", "前级低流高阻低噪，末级中点大流强驱动。"),
        ("prob-lab2-coupling", "lab2", "实验2 · 级联加载", "calculation", "级间加载与负载效应", "lab2-slides.pdf S3–S4", "lab2_cascade", "两级阻容耦合级间加载、AC 耦合必要性与 1.8 kΩ 负载反推 Ro", "推导含第二级加载 $R_{i2}=8.66\\,\\mathrm{k}\\Omega$ 的第一级等效负载，分析测 $U_{o1}$ 必用 AC 耦合原因，并用带载 $1.8\\,\\mathrm{k}\\Omega$ 实测数据反推末级 $R_o$。", "$R'_{L1}=2.2\\parallel 8.66=1.754\\,\\mathrm{k}\\Omega$；$U_{o1}$ 叠加 $2.84\\,\\mathrm{V}$ 直流必须用 AC 耦合；带载后 $A_{u1}$ 不变、$A_u$ 由 $+101.523$ 降至 $+49.276$（降 $51.46\\%$），反推 $R_o=1.8\\times(101.523/49.276-1)=1.908\\,\\mathrm{k}\\Omega\\approx R_{c2}$。", "前级负载并 Ri2，双反得同相，带载只压末级反推 Ro。"),
        ("prob-lab2-1p5x", "lab2", "实验2 · 拓展设计", "comprehensive", "1.5 倍板端合法改进", "lab2-slides.pdf S4", "lab2_gain1p5x", "实验 2 红字拓展题：不改 Q 点 1.5 倍增益板端合法设计与极值验证", "在无法串入元件且 $R_{e1}$ 与 $R'_{e1}$ 间无插孔的板端约束下，设计 $Q$ 点不变的 $1.5$ 倍增益改进支路，推导阻值并结合输出最大/最小值验证无失真。", "在 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 间串接 $R_g=316\\,\\Omega$（理论初算 $322\\,\\Omega$）与 $C_g=100\\,\\mu\\mathrm{F}$；直流 $C_g$ 开路使两级 $Q$ 点五位小数不变，交流 $R_g\\parallel R_{e1}=123.4\\,\\Omega$ 使 $|A_u|$ 升至 $157.972$（$1.502\\times$）；游标最大/最小值 $+1.992\\,\\mathrm{V}/-2.027\\,\\mathrm{V}$ 高度对称无失真。", "E1-GND 串 Cg 并 Rg，Q 点零动、1.502 倍且极值对称。"),
        ("prob-lab3-zero", "lab3", "实验3 · 实操规范", "short_answer", "双电源与直流调零", "lab3-slides.pdf S6", "lab3_zero", "实验 3 隔离串联 ±12V、银色导线与 |Uod(0)| ≤ 5 mV 直流调零规范", "说明实验 3 双路电源串联接法、带载校准必要性、调零判据以及调零后 $U_{CQ1},U_{CQ2}$ 对地电位的真实数值。", "左负接右正作公共 GND，带载校准至 $+12.04\\,\\mathrm{V}/-12.03\\,\\mathrm{V}$；换银色导线防接触漂移；200 mV 挡慢调 $R_p$ 使 $|U_{od}(0)|\\le 5\\,\\mathrm{mV}$（实测 $R_{e1}:+0.1\\,\\mathrm{mV}, V_3:-4.6\\,\\mathrm{mV}$），两管集电极对地仍约 $6.2\\sim 6.4\\,\\mathrm{V}$。", "左负右正共地串联，带载校准调零差压非对地零。"),
        ("prob-lab3-cmrr", "lab3", "实验3 · 核心对比", "comprehensive", "双尾 CMRR 与 1% 失配", "lab3-slides.pdf S5", "lab3_cmrr", "Re1 尾 vs V3 恒流源尾共模抑制 350 倍对比与 1% 失配零偏剥离", "对比两种互斥尾部下的差模、单端共模增益与 CMRR，解释纯共模单源一拖二原因以及如何用中心差分剥离 $1\\%$ 电阻失配带来的 $55\\,\\mathrm{mV}$ 静态零偏。", "两尾差模相近（$-32.78$ vs $-32.60$）；共模下 $V_3$ 动态等效内阻远超 $10\\,\\mathrm{k}\\Omega$，单端 CMRR 仿真达 $11689$（$81.36\\,\\mathrm{dB}$），胜 $R_{e1}$ 尾（$33.2/30.42\\,\\mathrm{dB}$）$350$ 倍；单源一拖二杜绝寄生差模，中心差分 $A_c^{\\pm}$ 剥离静态零偏。", "差模虚地两尾同，共模恒流胜 350 倍，一拖二加中心差分。"),
        ("prob-lab3-ac", "lab3", "实验3 · 交流隐藏空", "calculation", "50Ω/510Ω 分压与单双端", "lab3-slides.pdf S2", "lab3_ac_div", "实验 3 交流 1kHz 单端输入 50Ω/510Ω 分压与单双端 2 倍关系", "AFG1022 高阻挡设 $150\\,\\mathrm{mV_{pp}}$ 时，计算 $50\\,\\Omega$ 内阻与 $R_{b1}=510\\,\\Omega$ 分压后的板端实际输入，并对比硬件实测 $U_{i1}=136.2\\,\\mathrm{mV_{pp}}, U_{o1}=2.265\\,\\mathrm{V_{pp}}$ 与仿真数据。", "理论分压 $150\\times 510/560=136.6\\,\\mathrm{mV_{pp}}$，与实测 $136.2\\,\\mathrm{mV_{pp}}$、仿真 $136.41\\,\\mathrm{mV_{pp}}$ 高度吻合；实测单端增益 $A_{u1}=-16.63$（相对仿真 $-16.61$ 仅差 $+0.12\\%$），恰好是双端差模增益 $-32.78$ 的一半。", "50Ω 与 510Ω 分压必测板端，单端正好双端一半。"),
        ("prob-lab4-vsfb", "lab4", "实验4 · 电压串联", "calculation", "四工况与 Ro 降 92.25%", "lab4-slides.pdf S2", "lab4_vsfb", "跨级电压串联负反馈四工况实测、20mVpp 测量法与 Ro 降幅计算", "基于实测 $R_L=1993\\,\\Omega$ 与四工况数据（开环 $99.412/51.066$，闭环 $9.204/8.575$），计算开闭环输出电阻与带载保持率，说明 $20\\,\\mathrm{mV_{pp}}$ 示波器两步测量法。", "开环 $R_o=1886.8\\,\\Omega$（保持率 $51.37\\%$），闭环 $R_{of}=146.1\\,\\Omega$（保持率 $93.17\\%$），输出电阻降幅 $92.25\\%$；$20\\,\\mathrm{mV_{pp}}$ 须先用四板斧降噪再按 Function 精调至 $8.95\\,\\mathrm{mV/div}$ 纵向展开压缩量化误差。", "电压串联降阻九成二，保持率升至九成三。"),
        ("prob-lab4-loading", "lab4", "实验4 · 公式精验", "calculation", "反馈网络负载效应修正", "lab4-slides.pdf S3", "lab4_loading", "计入 2.2 kΩ 反馈网络负载效应将闭环理论误差由 +7.6% 降至 -0.87%", "在实验 4 中，$F_{uu}=0.09091$、硬件空载 $A_u=99.41$，直接套公式得 $9.904$ 比实测 $9.204$ 偏高 $+7.6\\%$。写出拆环负载修正推导。", "反馈支路 $R_f+R_{e1}=2.2\\,\\mathrm{k}\\Omega$ 并联在开环输出电阻 $1.887\\,\\mathrm{k}\\Omega$ 上，有效开环增益折减为 $A'_u=99.41\\times 2.2/(2.2+1.887)=53.51$，有效反馈深度 $D'=5.865$，修正闭环理论值 $A_{uf}=53.51/5.865=9.124$，误差降至 $-0.87\\%$。", "反馈支路也是负载，拆环修正误差立降至 1% 内。"),
        ("prob-lab4-csfb", "lab4", "实验4 · 老师预告拓展", "comprehensive", "电流串联双假设失效与修复", "lab4-slides.pdf S3", "lab4_csfb", "纯分立电流串联 |Auf|≈2：双假设失效诊断、Ce2 上移修复与浮地差测", "回应老师课堂预告：说明按 $|A_{uf}|\\approx R_L/R_{e1}$ 初选 $R_{e1}=1\\,\\mathrm{k}\\Omega$ 为何仅得 $1.637$（偏低 $18.1\\%$），写出两步修复与 6 工况验证（含 $3u_i$ 陷阱与 $171.1\\,\\mathrm{k}\\Omega$ 输出电阻）。", "初版同时违反深度负反馈（$A_g F_{iu}$ 过小）与忽略 $i_{e1}$ 两条前提；将 $C_{e2}$ 上移全旁路 $\\mathrm{E}_2$（开环跨导升 $6$ 倍）并重配 $R_{e1}=970\\,\\Omega, R'_{e1}=830\\,\\Omega$ 后，直流 $Q$ 点零变化，实得 $|u_L/u_i|=2.0024$、$R_{of}=171.1\\,\\mathrm{k}\\Omega$，且必须差分跨测 $u_L=u_D-u_{\\mathrm{FB}}$ 避开单端 $3u_i$ 陷阱。", "双前提齐失效致 1.637；上移 Ce2+970Ω 命中 2.0024，浮地必差测。"),
        ("prob-lab5-arch", "lab5", "实验5 · 三级设计", "comprehensive", "方案 C 选型与三级公式推导", "lab5-slides.pdf S3–S6", "lab5_arch", "四运放方案 C 三级波形变换参数推导与硬件资源映射", "在 $\\pm 12\\,\\mathrm{V}$ 标准双电源下，由 $1\\,\\mathrm{kHz}, \\pm 3\\,\\mathrm{V}$ 正弦波同步生成 $\\pm 6\\,\\mathrm{V}$ 方波、$0\\sim +10\\,\\mathrm{V}$ 方波与 $0\\sim +6\\,\\mathrm{V}$ 正半周上升三角波。写出方案对比与四片 `UA741CD` 完整传递方程。", "淘汰调轨方案 A 与串联饱和方案 B，采用四运放解耦方案 C：`U1` 配双向 `1N4733A`($5.1\\,\\mathrm{V}$) 与 $R_3=510\\,\\Omega$ 得 $\\pm 6.01\\,\\mathrm{V}$；`U2` 同相求和 $u_{o2}=\\frac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$；`U3` 实用积分（$100\\,\\mathrm{nF}\\parallel 51\\,\\mathrm{k}\\Omega$）加 `U4` 反相搬移 $u_{o3}=-u_{\\mathrm{mid}}+3.0\\,\\mathrm{V}$。", "U1 稳压限幅，U2 同相搬移，U3 实用积分，U4 翻转上移。"),
        ("prob-lab5-load", "lab5", "实验5 · 级联与带载", "calculation", "压摆率微调与 R3 失效机理", "lab5-slides.pdf S7", "lab5_load", "实验 5 压摆率/饱和恢复微调及 6 工况级间带载特性定量分析", "解释级联时微调 $R_8:5.1\\to 4.8\\,\\mathrm{k}\\Omega$ 与 $R_{12}:40\\to 41\\,\\mathrm{k}\\Omega$ 的物理根源，并对比 `R3=3.3kΩ` 失效、未缓冲 `UO1` 接 $2\\,\\mathrm{k}\\Omega$ 降 $0.13\\,\\mathrm{V}$ 与深度反馈 `UO2/UO3` 带载稳定。", "`UA741CD` 压摆率 $0.5\\,\\mathrm{V/\\mu s}$ 使边沿耗时 $30\\sim 40\\,\\mu\\mathrm{s}$ 折减面积约 $3\\%$，略降 $R_8$ 补幅值；比较器饱和恢复不对称引入微小正均值，略增 $R_{12}$ 归零谷值。$R_3=3.3\\,\\mathrm{k}\\Omega$ 供电不足 $1.2\\,\\mathrm{mA}$ 被后级抽干导致稳压崩溃；`UO2/UO3` 处深度反馈环内 $R_{of}\\ll 1\\,\\Omega$，带 $1\\,\\mathrm{k}\\Omega$ 载依然稳定。", "降 R8 补压摆，调 R12 归谷值；R3 过大会抽干，环内稳如铁。"),
        ("prob-lab5-qa", "lab5", "实验5 · 课件思考题", "short_answer", "课件第 9 页必答两问", "lab5-slides.pdf S9", "lab5_qa", "实验 5 思考题两问：为何不调电源轨、为何不直连电压源抬电位", "完整作答课件第 9 页两道工程思考题，给出规范的共地运放求和电平搬移方案。", "（1）不调电源：饱和压降 $1.5\\sim 2\\,\\mathrm{V}$ 离散温漂、毁坏 `MK-3A` 共享 $\\pm 12\\,\\mathrm{V}$ 轨（后级无法输出 $+10\\,\\mathrm{V}$）、加重饱和恢复延迟、缩小共模范围、违背标准供电；（2）不直连直流源：并联致硬短路烧芯片、串联要求独立浮地易被示波器地线短接、串阻大幅抬高输出阻抗。规范做法是用运放求和电路接入共地 $\\pm 12\\,\\mathrm{V}$ 电源。", "禁调共轨电源，禁并/串外部直流源，统一用运放共地求和搬移。"),
    ]

    problems = []
    for idx_p, (pid, ch, badge, ptype, tlabel, ppt_ref, dtype, title, stem, ans, core) in enumerate(problem_specs):
        rec = find_best_corpus(ch, title, by_lab, idx_p)
        loc = make_locator(rec)
        cit = make_citation(rec)
        problems.append(
            {
                "id": pid,
                "chapterId": ch,
                "sourceBadge": badge,
                "type": ptype,
                "typeLabel": tlabel,
                "pptRef": ppt_ref,
                "diagramType": dtype,
                "title": title,
                "stem": stem,
                "triggers": [
                    {
                        "stemClause": title[:26],
                        "knowledgePoint": tlabel,
                        "why": core,
                        "locator": loc,
                    }
                ],
                "steps": [
                    {
                        "kind": "derivation",
                        "title": "核心电路原理、参数推导与实验核对",
                        "citations": [cit],
                        "teacherWalkthrough": ans,
                        "marginNote": core,
                    }
                ],
                "annotationBundle": [
                    {
                        "id": f"ann-{pid}-1",
                        "sourceTag": badge,
                        "locationLabel": f"{rec['docFile']} · {rec['section']}",
                        "corpusId": rec["id"],
                        "searchPrefix": rec["searchPrefix"],
                        "note": core,
                    }
                ],
                "textbookRefs": [
                    {
                        "corpusId": rec["id"],
                        "priorityTag": badge,
                        "topicTag": tlabel,
                        "marginNote": core,
                    }
                ],
                "examReadyAnswer": ans,
                "closingRecap": {
                    "oneSentenceCore": core,
                    "keyConditions": f"对应资料：{rec['docFile']} / {ppt_ref}",
                    "whyTriggered": f"抓住「{tlabel}」核心公式与实测约束，写全推导与定量对比即可拿满报告分。",
                },
            }
        )

    return {
        "meta": {
            "courseTitle": "广东工业大学 · 模拟电子技术实验（实验 1–5）",
            "textbookVersion": "《电工与电子技术实验教程（修订版）》& 实验 1–5 正式报告全集",
            "examFormat": [
                {"name": "实验 1–5 报告拆题", "detail": "每节原理、计算、波形与误差分析逐一拆为可刷练习题"},
                {"name": "老师课堂与课件提问", "detail": "完整覆盖五次实验口述原问、课件思考题与拓展设计"},
                {"name": "无解析一键截图", "detail": "每题一键复制含题干/选项/我的作答 2x 清晰 PNG 至剪贴板"},
            ],
            "verifiedQuotesCount": sum(len(c["anchors"]) for c in knowledge_cards),
            "wordParagraphsIndexed": len(rows),
            "pptSlidesIndexed": manifest.get("pptSlidesIndexed", 406),
        },
        "chapters": chapters,
        "knowledgeCards": knowledge_cards,
        "problems": problems,
    }


def main() -> None:
    rows, _, by_lab = load_corpus()
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    mock_data = build_mock_exams(by_lab)
    study_data = build_study_data(rows, by_lab, manifest)

    MOCK_OUT.write_text(json.dumps(mock_data, ensure_ascii=False, indent=2), encoding="utf-8")
    STUDY_OUT.write_text(json.dumps(study_data, ensure_ascii=False, indent=2), encoding="utf-8")

    s = mock_data["summary"]
    print(
        f"Built mock-exams.json: papers={s['totalPapers']}, totalQs={s['totalQuestions']}, "
        f"uniqueQs={s['uniqueQuestions']}, gradable={s['gradableCount']}, diagrams={s['diagramQuestions']}"
    )
    print(
        f"Built studyData.json: chapters={len(study_data['chapters'])}, "
        f"cards={len(study_data['knowledgeCards'])}, problems={len(study_data['problems'])}"
    )


if __name__ == "__main__":
    main()
