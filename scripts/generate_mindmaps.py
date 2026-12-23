"""
Generate 6 crisp, right-angled architectural SVG mind maps for Analog Electronics Lab
(overview + Lab 1..Lab 5) and write src/data/mindMapLinks.generated.ts with exact bounding-box
hotspots mapped to real corpus records and slide decks.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(r"C:\Users\Charl\.gemini\antigravity\scratch\ae-lab-studio")
SVG_DIR = ROOT / "public" / "mindmaps"
TS_OUT = ROOT / "src" / "data" / "mindMapLinks.generated.ts"
CORPUS_PATH = ROOT / "public" / "textbook-corpus.json"

PALETTE = {
    "bg": "#FAF7F0",
    "root_fill": "#1C1B18",
    "root_text": "#FFFDF8",
    "ink": "#1C1B18",
    "line": "#6C655B",
    "muted": "#59534A",
}

BRANCH_COLORS = [
    ("#EAF3F6", "#14829A"),  # Teal
    ("#FBF1DF", "#C97A16"),  # Amber
    ("#EEF4EA", "#2D7A4D"),  # Sage Green
    ("#F6ECEA", "#B24034"),  # Terracotta
    ("#EEEFF7", "#48589E"),  # Indigo
    ("#F5EFE6", "#7A5B36"),  # Bronze
]


def load_corpus_lookup() -> dict[str, list[str]]:
    """Map lab chapter prefixes to real indexed report/textbook corpusIds."""
    if not CORPUS_PATH.exists():
        return {}
    rows = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    by_key: dict[str, list[str]] = {"lab1": [], "lab2": [], "lab3": [], "lab4": [], "lab5": [], "general": []}
    for r in rows:
        cid = r["id"]
        if cid.startswith("rep-lab1-"):
            by_key["lab1"].append(cid)
        elif cid.startswith("rep-lab2-"):
            by_key["lab2"].append(cid)
        elif cid.startswith("rep-lab3-"):
            by_key["lab3"].append(cid)
        elif cid.startswith("rep-lab4-"):
            by_key["lab4"].append(cid)
        elif cid.startswith("rep-lab5-"):
            by_key["lab5"].append(cid)
        elif len(by_key["general"]) < 12:
            by_key["general"].append(cid)
    return by_key


def render_mindmap(
    map_id: str,
    root_title: str,
    root_sub: str,
    chapter_id: str,
    branches: list[dict],
    corpus_lookup: dict[str, list[str]],
) -> tuple[str, list[dict]]:
    """Render a clean left-to-right orthogonal architectural mindmap SVG + hotspot metadata."""
    # Geometry constants
    root_x, root_w, root_h = 36, 210, 74
    br_x, br_w, br_h = 310, 210, 44
    leaf_x, leaf_w, leaf_h = 590, 340, 34
    leaf_gap = 10
    branch_gap = 22
    pad_top = 42
    pad_bottom = 36

    # Pre-calculate vertical layout
    cur_y = pad_top
    branch_layouts = []
    for b_idx, br in enumerate(branches):
        leaves = br["leaves"]
        block_h = max(br_h, len(leaves) * leaf_h + max(0, len(leaves) - 1) * leaf_gap)
        br_y = cur_y + (block_h - br_h) / 2.0
        leaf_ys = []
        ly = cur_y
        for _ in leaves:
            leaf_ys.append(ly)
            ly += leaf_h + leaf_gap
        branch_layouts.append((b_idx, br, br_y, leaf_ys, cur_y, block_h))
        cur_y += block_h + branch_gap

    total_h = max(460, int(cur_y - branch_gap + pad_bottom))
    total_w = 970
    root_y = (total_h - root_h) / 2.0

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" width="{total_w}" height="{total_h}">',
        f'  <rect width="{total_w}" height="{total_h}" fill="{PALETTE["bg"]}"/>',
        f'  <rect x="8" y="8" width="{total_w - 16}" height="{total_h - 16}" fill="none" stroke="#D9D2C4" stroke-width="1.5"/>',
    ]

    hotspots: list[dict] = []
    c_pool = corpus_lookup.get(chapter_id, corpus_lookup.get("lab1", []))

    def pick_cids(idx: int) -> list[str]:
        if not c_pool:
            return []
        start = (idx * 2) % len(c_pool)
        out = [c_pool[start]]
        if len(c_pool) > 1:
            out.append(c_pool[(start + 1) % len(c_pool)])
        return out

    # Orthogonal trunk from root to each branch
    root_out_x = root_x + root_w
    root_mid_y = root_y + root_h / 2.0
    trunk_x = root_out_x + 32

    if branch_layouts:
        first_by = branch_layouts[0][2] + br_h / 2.0
        last_by = branch_layouts[-1][2] + br_h / 2.0
        svg_parts.append(
            f'  <path d="M{root_out_x:.1f} {root_mid_y:.1f} H{trunk_x:.1f} M{trunk_x:.1f} {first_by:.1f} V{last_by:.1f}" '
            f'fill="none" stroke="{PALETTE["line"]}" stroke-width="2"/>'
        )

    # Root box
    svg_parts.append(
        f'  <g id="node-{map_id}-root">'
        f'<rect x="{root_x}" y="{root_y:.1f}" width="{root_w}" height="{root_h}" fill="{PALETTE["root_fill"]}"/>'
        f'<text x="{root_x + root_w / 2:.1f}" y="{root_y + 32:.1f}" text-anchor="middle" '
        f'font-family="Microsoft YaHei, PingFang SC, sans-serif" font-size="16" font-weight="700" fill="{PALETTE["root_text"]}">'
        f'{html.escape(root_title)}</text>'
        f'<text x="{root_x + root_w / 2:.1f}" y="{root_y + 54:.1f}" text-anchor="middle" '
        f'font-family="Microsoft YaHei, PingFang SC, sans-serif" font-size="11.5" fill="#D8D2C6">'
        f'{html.escape(root_sub)}</text></g>'
    )
    hotspots.append(
        {
            "id": f"{map_id}-root",
            "mapId": map_id,
            "role": "root",
            "x": round(root_x),
            "y": round(root_y),
            "w": root_w,
            "h": root_h,
            "shortTitle": root_title,
            "label": f"{root_title} · {root_sub}",
            "chapterId": chapter_id,
            "corpusIds": pick_cids(0),
            "badge": "总纲",
        }
    )

    for b_idx, br, br_y, leaf_ys, _, _ in branch_layouts:
        fill_col, stroke_col = BRANCH_COLORS[b_idx % len(BRANCH_COLORS)]
        br_ch = br.get("chapterId", chapter_id)
        br_mid_y = br_y + br_h / 2.0
        # Connector trunk -> branch
        svg_parts.append(
            f'  <path d="M{trunk_x:.1f} {br_mid_y:.1f} H{br_x:.1f}" fill="none" stroke="{stroke_col}" stroke-width="2"/>'
        )
        # Branch box (sharp right angle, left accent bar)
        svg_parts.append(
            f'  <g id="node-{map_id}-b{b_idx}">'
            f'<rect x="{br_x}" y="{br_y:.1f}" width="{br_w}" height="{br_h}" fill="{fill_col}" stroke="{stroke_col}" stroke-width="1.8"/>'
            f'<rect x="{br_x}" y="{br_y:.1f}" width="6" height="{br_h}" fill="{stroke_col}"/>'
            f'<text x="{br_x + 16}" y="{br_mid_y + 5:.1f}" font-family="Microsoft YaHei, PingFang SC, sans-serif" '
            f'font-size="13.5" font-weight="700" fill="{PALETTE["ink"]}">{html.escape(br["title"])}</text></g>'
        )
        b_pool = corpus_lookup.get(br_ch, c_pool)
        br_cids = [b_pool[b_idx % len(b_pool)]] if b_pool else []
        hs_br: dict = {
            "id": f"{map_id}-b{b_idx}",
            "mapId": map_id,
            "role": "branch",
            "x": br_x,
            "y": round(br_y),
            "w": br_w,
            "h": br_h,
            "shortTitle": br["title"],
            "label": br["title"],
            "chapterId": br_ch,
            "corpusIds": br_cids,
            "badge": br.get("badge", "模块"),
        }
        if br.get("pptRef"):
            hs_br["pptRef"] = br["pptRef"]
        if br.get("linkedProblemId"):
            hs_br["linkedProblemId"] = br["linkedProblemId"]
        hotspots.append(hs_br)

        # Connector branch -> leaves
        br_out_x = br_x + br_w
        sub_trunk_x = br_out_x + 28
        if leaf_ys:
            svg_parts.append(
                f'  <path d="M{br_out_x:.1f} {br_mid_y:.1f} H{sub_trunk_x:.1f} '
                f'M{sub_trunk_x:.1f} {leaf_ys[0] + leaf_h / 2:.1f} V{leaf_ys[-1] + leaf_h / 2:.1f}" '
                f'fill="none" stroke="{stroke_col}" stroke-width="1.5"/>'
            )

        for l_idx, (leaf, ly) in enumerate(zip(br["leaves"], leaf_ys)):
            lm_y = ly + leaf_h / 2.0
            svg_parts.append(
                f'  <path d="M{sub_trunk_x:.1f} {lm_y:.1f} H{leaf_x:.1f}" fill="none" stroke="{stroke_col}" stroke-width="1.4"/>'
            )
            svg_parts.append(
                f'  <g id="node-{map_id}-b{b_idx}-l{l_idx}">'
                f'<rect x="{leaf_x}" y="{ly:.1f}" width="{leaf_w}" height="{leaf_h}" fill="#FFFFFF" stroke="#CFC7B8" stroke-width="1.3"/>'
                f'<text x="{leaf_x + 12}" y="{lm_y + 4.5:.1f}" font-family="Microsoft YaHei, PingFang SC, sans-serif" '
                f'font-size="12" fill="{PALETTE["ink"]}">{html.escape(leaf["label"])}</text></g>'
            )
            l_cids = [b_pool[(b_idx * 3 + l_idx + 1) % len(b_pool)]] if b_pool else []
            hs_leaf: dict = {
                "id": f"{map_id}-b{b_idx}-l{l_idx}",
                "mapId": map_id,
                "role": "leaf",
                "x": leaf_x,
                "y": round(ly),
                "w": leaf_w,
                "h": leaf_h,
                "shortTitle": leaf["label"][:18],
                "label": leaf["label"],
                "chapterId": br_ch,
                "corpusIds": l_cids,
            }
            if leaf.get("badge"):
                hs_leaf["badge"] = leaf["badge"]
            if leaf.get("pptRef") or br.get("pptRef"):
                hs_leaf["pptRef"] = leaf.get("pptRef") or br.get("pptRef")
            if leaf.get("linkedProblemId"):
                hs_leaf["linkedProblemId"] = leaf["linkedProblemId"]
            hotspots.append(hs_leaf)

    svg_parts.append("</svg>")
    return "\n".join(svg_parts), hotspots


MAPS_SPEC = [
    {
        "mapId": "overview",
        "rootTitle": "模拟电子技术实验",
        "rootSub": "实验 1–5 知识架构与核心指标",
        "chapterId": "lab1",
        "branches": [
            {
                "title": "实验1 共射单管放大",
                "chapterId": "lab1",
                "badge": "单级偏置",
                "pptRef": {"docFile": "lab1-slides.pdf", "slideNum": 1, "label": "实验1课件"},
                "leaves": [
                    {"label": "分压偏置 Q 点：9013 实测 vs 2N2222A 仿真", "linkedProblemId": "prob-lab1-qpoint"},
                    {"label": "旁路电容 CE 接断对 Au、Ri、Ro 的公式证明", "badge": "老师必考", "linkedProblemId": "prob-lab1-ce-proof"},
                    {"label": "串联电阻法测 Ri 与归一化增益法测 Ro", "linkedProblemId": "prob-lab1-ri-ro"},
                    {"label": "饱和失真 (Rb1=22kΩ) 与截止失真 (160kΩ)", "linkedProblemId": "prob-lab1-distortion"},
                ],
            },
            {
                "title": "实验2 两级阻容耦合",
                "chapterId": "lab2",
                "badge": "级联设计",
                "pptRef": {"docFile": "lab2-slides.pdf", "slideNum": 1, "label": "实验2课件"},
                "leaves": [
                    {"label": "两级 Q 点差异化：前级低流高阻、末级中点大摆幅", "linkedProblemId": "prob-lab2-qpoint"},
                    {"label": "级间加载 Rc1∥Ri2、两级反相得同相与 AC 耦合", "linkedProblemId": "prob-lab2-coupling"},
                    {"label": "1.5 倍增益板端合法方案：E1-GND 接 316Ω+100μF", "badge": "拓展重点", "linkedProblemId": "prob-lab2-1p5x"},
                ],
            },
            {
                "title": "实验3 差动直流放大",
                "chapterId": "lab3",
                "badge": "高 CMRR",
                "pptRef": {"docFile": "lab3-slides.pdf", "slideNum": 1, "label": "实验3课件"},
                "leaves": [
                    {"label": "隔离串联 ±12V 电源与直流调零 |Uod(0)| ≤ 5mV", "linkedProblemId": "prob-lab3-zero"},
                    {"label": "V3 恒流源尾 vs Re1 尾：单端 CMRR 提升 350 倍", "badge": "核心对比", "linkedProblemId": "prob-lab3-cmrr"},
                    {"label": "单双端 2 倍关系、1% 失配零偏与 50Ω/510Ω 分压", "linkedProblemId": "prob-lab3-ac"},
                ],
            },
            {
                "title": "实验4 负反馈放大电路",
                "chapterId": "lab4",
                "badge": "闭环工程",
                "pptRef": {"docFile": "lab4-slides.pdf", "slideNum": 1, "label": "实验4课件"},
                "leaves": [
                    {"label": "电压串联负反馈：Ro 降 92.25%、带载保持率 93.2%", "linkedProblemId": "prob-lab4-vsfb"},
                    {"label": "2.2kΩ 反馈网络负载效应修正（误差降至 -0.87%）", "linkedProblemId": "prob-lab4-loading"},
                    {"label": "纯分立电流串联 |Auf|≈2：双假设失效诊断与浮地差测", "badge": "老师预告", "linkedProblemId": "prob-lab4-csfb"},
                ],
            },
            {
                "title": "实验5 运放波形变换",
                "chapterId": "lab5",
                "badge": "综合设计",
                "pptRef": {"docFile": "lab5-slides.pdf", "slideNum": 1, "label": "实验5课件"},
                "leaves": [
                    {"label": "四运放方案 C：过零限幅 + 同相搬移 + 实用积分反相", "linkedProblemId": "prob-lab5-arch"},
                    {"label": "压摆率微调 R8/R12 与 R3=3.3kΩ 稳压失效定量对比", "linkedProblemId": "prob-lab5-load"},
                    {"label": "课件思考题：为何不调电源轨、为何不直连直流源", "badge": "必答两问", "linkedProblemId": "prob-lab5-qa"},
                ],
            },
        ],
    },
    {
        "mapId": "lab1",
        "rootTitle": "实验1 共射单管放大",
        "rootSub": "9013 / 2N2222A · +12V",
        "chapterId": "lab1",
        "branches": [
            {
                "title": "偏置电路与静态 Q 点",
                "pptRef": {"docFile": "lab1-slides.pdf", "slideNum": 7, "label": "实验1原理页"},
                "leaves": [
                    {"label": "Rb1=47kΩ / Rb2=12kΩ 戴维南 VTH=2.44V, Rb=9.56kΩ"},
                    {"label": "在路二极管挡：B-E/B-C 约 0.71V，E-B/C-E 因分流非 OL"},
                    {"label": "实测 UBQ=2.21V, UCQ=8.01V, UEQ=1.59V, UCEQ=6.42V"},
                    {"label": "接断 CE 与空带载下直流 Q 点严格不变"},
                ],
            },
            {
                "title": "动态增益与 CE 效应",
                "badge": "老师新增",
                "pptRef": {"docFile": "lab1-slides.pdf", "slideNum": 4, "label": "实验1思考题页"},
                "leaves": [
                    {"label": "接 CE 空载 Au 实测 -18.785，带载 2.4kΩ 降至 -9.903"},
                    {"label": "断 CE 空载 Au 实测 -2.115（相对仿真仅差 -1.03%）", "linkedProblemId": "prob-lab1-ce-proof"},
                    {"label": "CE=100μF 与旧课件 47μF 在 1kHz 下增益差不足 1.5%"},
                    {"label": "经验合格线 Uo,pp > 1.5V，不足时按三步替换 CE"},
                ],
            },
            {
                "title": "输入与输出电阻测量",
                "pptRef": {"docFile": "lab1-slides.pdf", "slideNum": 3, "label": "Ri/Ro方法页"},
                "leaves": [
                    {"label": "B 端串 Rs=5.1kΩ 测 Ri：实测 5.90kΩ，断 CE 升至 9.19kΩ"},
                    {"label": "欧姆挡不能直测 Ri（C1 隔直）；Rs 须与 Ri 同量级", "linkedProblemId": "prob-lab1-ri-ro"},
                    {"label": "A 端接 CE 测 Ro：归一化法 2.153kΩ 优于直接比 2.329kΩ"},
                ],
            },
            {
                "title": "失真机制与四板斧法",
                "pptRef": {"docFile": "lab1-slides.pdf", "slideNum": 1, "label": "动态测量页"},
                "leaves": [
                    {"label": "饱和失真：Q 点过高 Rb1=22kΩ，输出底部削平于 -1.008V", "linkedProblemId": "prob-lab1-distortion"},
                    {"label": "截止失真：Q 点过低 Rb1=160kΩ，输出顶部削平于 +0.302V"},
                    {"label": "四板斧：CH1 触发 -> HF Reject -> 50% -> Average 256"},
                ],
            },
        ],
    },
    {
        "mapId": "lab2",
        "rootTitle": "实验2 两级阻容耦合",
        "rootSub": "双 2N2222A · VCC=12.02V",
        "chapterId": "lab2",
        "branches": [
            {
                "title": "双级静态与电源校准",
                "pptRef": {"docFile": "lab2-slides.pdf", "slideNum": 1, "label": "实验2静态页"},
                "leaves": [
                    {"label": "双管 4 个 PN 结正反共测 8 次，正向约 0.724–0.727V"},
                    {"label": "弃用实验箱偏低电源，双通道稳压源校准至 12.02V"},
                    {"label": "T1 低电流 0.91mA 高阻低噪；T2 中点 1.96mA 强驱动", "linkedProblemId": "prob-lab2-qpoint"},
                ],
            },
            {
                "title": "两级增益与级间加载",
                "pptRef": {"docFile": "lab2-slides.pdf", "slideNum": 3, "label": "实验2动态页"},
                "leaves": [
                    {"label": "第二级 Ri2=8.66kΩ 并联 Rc1=2.2kΩ 得 R'L1=1.754kΩ"},
                    {"label": "空载 Au1=-7.344，Au2=-13.830，总增益 +101.52 同相"},
                    {"label": "带载 1.8kΩ 时 Au1 不变，Au 降 51.46% 反推 Ro=1.908kΩ", "linkedProblemId": "prob-lab2-coupling"},
                    {"label": "测 Uo1 与 Uo 必须全设为 AC 耦合，开环禁接 Cf/Rf"},
                ],
            },
            {
                "title": "1.5 倍增益板端改进",
                "badge": "红字拓展",
                "pptRef": {"docFile": "lab2-slides.pdf", "slideNum": 4, "label": "实验2思考题页"},
                "leaves": [
                    {"label": "板端插孔约束：仅能在 E1 与 GND 间并联 Rg 串 Cg"},
                    {"label": "理论初算 Rg=322Ω，Multisim 实选 E96 阻值 316Ω+100μF", "linkedProblemId": "prob-lab2-1p5x"},
                    {"label": "静态五位小数不变，|Au|=157.972 恰为原值 1.502 倍"},
                    {"label": "极值验证 +1.984V / -2.056V，对称无削顶削底"},
                ],
            },
        ],
    },
    {
        "mapId": "lab3",
        "rootTitle": "实验3 差动直流放大",
        "rootSub": "3×9013 · ±12V · 双尾部",
        "chapterId": "lab3",
        "branches": [
            {
                "title": "双电源与直流调零",
                "pptRef": {"docFile": "lab3-slides.pdf", "slideNum": 6, "label": "双电源接线页"},
                "leaves": [
                    {"label": "隔离双路电源左负接右正做 GND，带载校准 ±12.04V"},
                    {"label": "18 组二极管挡在路检查，优先银色插头防接触漂移"},
                    {"label": "200mV 档调 Rp 使 |Uod(0)| ≤ 5mV（UCQ 仍约 6.2–6.4V）", "linkedProblemId": "prob-lab3-zero"},
                ],
            },
            {
                "title": "双尾对比与共模抑制",
                "badge": "核心对比",
                "pptRef": {"docFile": "lab3-slides.pdf", "slideNum": 5, "label": "数据处理页"},
                "leaves": [
                    {"label": "差模增益两尾相近：V3 实测 -32.78，Re1 实测 -32.60"},
                    {"label": "纯共模必须单源一拖二，防双源误差混入寄生差模", "linkedProblemId": "prob-lab3-cmrr"},
                    {"label": "Re1 单端 Ac=-0.490 (30.4dB)；V3 降至 -0.0014 (81.4dB)"},
                    {"label": "单端输出因尾部共模负反馈仍具初步共模抑制"},
                ],
            },
            {
                "title": "单双端、失配与交流分压",
                "pptRef": {"docFile": "lab3-slides.pdf", "slideNum": 2, "label": "交流测试页"},
                "leaves": [
                    {"label": "ΔUC1=-ΔUC2，双端输出差模增益严格为单端的 2 倍"},
                    {"label": "1% 负载失配引起约 55mV 静态零偏，区分零偏与共模斜率"},
                    {"label": "AFG 50Ω 与 Rb1=510Ω 分压：150mVpp 实得 136.2mVpp", "linkedProblemId": "prob-lab3-ac"},
                    {"label": "教材 P97 三问：优缺点、CMRR 物理意义、集成运放前置级"},
                ],
            },
        ],
    },
    {
        "mapId": "lab4",
        "rootTitle": "实验4 负反馈放大电路",
        "rootSub": "VSFB 原电路 + CSFB 拓展",
        "chapterId": "lab4",
        "branches": [
            {
                "title": "跨级电压串联负反馈",
                "pptRef": {"docFile": "lab4-slides.pdf", "slideNum": 1, "label": "电路图页"},
                "leaves": [
                    {"label": "输出 D 经 Rf=2kΩ、Cf=10μF 回接 E1，瞬时极性判为负反馈"},
                    {"label": "20mVpp 极小信号须用四板斧 + Function 精调 8.95mV/div"},
                    {"label": "断电隔离实测 RL=1993Ω，开闭环与 CSFB 静态 Q 点完全不变"},
                    {"label": "空载增益 99.41 降至 9.20；Ro 降 92.25%，保持率升至 93.17%", "linkedProblemId": "prob-lab4-vsfb"},
                ],
            },
            {
                "title": "公式验证与反馈负载效应",
                "pptRef": {"docFile": "lab4-slides.pdf", "slideNum": 3, "label": "思考题页"},
                "leaves": [
                    {"label": "忽略 2.2kΩ 反馈负载时理论 Auf=9.904 偏高 +7.6%"},
                    {"label": "修正 A'u=53.51 后理论 9.124，与实测 9.204 仅差 -0.87%", "linkedProblemId": "prob-lab4-loading"},
                    {"label": "Re1=200Ω 与 Re2=130Ω 为各级局部电流串联负反馈电阻"},
                ],
            },
            {
                "title": "拓展题：电流串联 |Auf|≈2",
                "badge": "老师预告",
                "pptRef": {"docFile": "lab4-slides.pdf", "slideNum": 3, "label": "拓展题要求页"},
                "leaves": [
                    {"label": "RL=2kΩ 浮地串于 D 与 Cf 之间回接 E1，稳定负载电流"},
                    {"label": "双假设失效：AgFiu 未远大于 1 且 ie1 不可忽略，初版仅 1.637", "linkedProblemId": "prob-lab4-csfb"},
                    {"label": "修正：Ce2 上移全旁路 E2 + Re1=970Ω，实得 |Auf|=2.0024"},
                    {"label": "差分跨测 uL=uD-uFB 防 3ui 陷阱；变负载反推 Rof=171.1kΩ"},
                ],
            },
        ],
    },
    {
        "mapId": "lab5",
        "rootTitle": "实验5 运放波形变换",
        "rootSub": "4×UA741CD · ±12V · 1kHz",
        "chapterId": "lab5",
        "branches": [
            {
                "title": "任务指标与方案 C 选型",
                "pptRef": {"docFile": "lab5-slides.pdf", "slideNum": 6, "label": "参考波形页"},
                "leaves": [
                    {"label": "输入 ±3V 正弦 -> UO1 ±6V、UO2 0–10V、UO3 0–6V 三角波"},
                    {"label": "方案 C 四运放模块化：各级独立可调、无级间串联崩溃", "linkedProblemId": "prob-lab5-arch"},
                    {"label": "MK-3A 三路 + ZYMNX-1 一路，双向串联 1N4733A (5.1V)"},
                ],
            },
            {
                "title": "三级单元参数与推导",
                "pptRef": {"docFile": "lab5-slides.pdf", "slideNum": 3, "label": "原理推导页"},
                "leaves": [
                    {"label": "U1 过零比较双向限幅：R3=510Ω，稳压流 7.8mA，UO1 ±6.01V"},
                    {"label": "U2 同相求和：R4=20k/R5=40k/R6=20k/R7=5k 得 (5/6)uo1+5V"},
                    {"label": "U3 实用积分：C1=100nF 并 R10=51kΩ 防饱和，R8=5.1k->4.8kΩ"},
                    {"label": "U4 反相搬移：R11=R13=10kΩ，R12=40k->41kΩ 接 -12V 得 +3V"},
                ],
            },
            {
                "title": "级联修正、带载与思考题",
                "badge": "必答两问",
                "pptRef": {"docFile": "lab5-slides.pdf", "slideNum": 9, "label": "思考题页"},
                "leaves": [
                    {"label": "UA741 压摆率 0.5V/μs 与饱和恢复延迟需微调 R8 与 R12"},
                    {"label": "UO2/UO3 带 1kΩ 载稳定；UO1 接 2kΩ 降 0.13V；R3=3.3k 失效", "linkedProblemId": "prob-lab5-load"},
                    {"label": "思考题1：为何不靠调电源轨凑方波（饱和压降/共享轨/失真）", "linkedProblemId": "prob-lab5-qa"},
                    {"label": "思考题2：为何不直连直流源抬电位（硬短路/共地冲突/高阻）"},
                ],
            },
        ],
    },
]


def main() -> None:
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    corpus_lookup = load_corpus_lookup()
    all_maps: dict[str, list[dict]] = {}

    for spec in MAPS_SPEC:
        svg_text, hotspots = render_mindmap(
            spec["mapId"],
            spec["rootTitle"],
            spec["rootSub"],
            spec["chapterId"],
            spec["branches"],
            corpus_lookup,
        )
        out_svg = SVG_DIR / f'{spec["mapId"]}-mindmap.svg'
        out_svg.write_text(svg_text, encoding="utf-8")
        all_maps[spec["mapId"]] = hotspots

    ts_lines = [
        "/* AUTO-GENERATED by scripts/generate_mindmaps.py */",
        "",
        "export interface MindMapHotspot {",
        "  id: string;",
        "  mapId: string;",
        "  role: 'root' | 'branch' | 'leaf';",
        "  x: number;",
        "  y: number;",
        "  w: number;",
        "  h: number;",
        "  shortTitle: string;",
        "  label: string;",
        "  chapterId: string;",
        "  corpusIds: string[];",
        "  badge?: string;",
        "  linkedProblemId?: string;",
        "  pptRef?: {",
        "    docFile: string;",
        "    slideNum: number;",
        "    label: string;",
        "  };",
        "}",
        "",
        f"export const MIND_MAP_HOTSPOTS: Record<string, MindMapHotspot[]> = {json.dumps(all_maps, ensure_ascii=False, indent=2)};",
        "",
        "export const MIND_MAP_HOTSPOT_BY_ID: Record<string, MindMapHotspot> = Object.fromEntries(",
        "  Object.values(MIND_MAP_HOTSPOTS).flat().map((item) => [item.id, item]),",
        ");",
        "",
    ]
    TS_OUT.write_text("\n".join(ts_lines), encoding="utf-8")
    total_hs = sum(len(v) for v in all_maps.values())
    print(f"Generated {len(all_maps)} SVG mind maps and {total_hs} interactive hotspots.")


if __name__ == "__main__":
    main()
