"""Lab 3 (Differential DC Amplifier) and Lab 4 (Negative Feedback Amplifier) questions.
Covers EVERY report section AND EVERY teacher-posed question (verbatim oral + slide + textbook + extension).
"""

LAB3_QUESTIONS = [
    # ---------- Lab 3: Teacher Oral, Slide & Textbook Questions ----------
    {
        "id": "L3-T01",
        "chapterId": "lab3",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件数据处理③",
        "sourceLabel": "实验3 课件数据处理 ③ · 双尾部性能对比",
        "searchKeyword": "恒流源 V3 Re1 10kΩ 差模增益 共模增益 CMRR 350倍",
        "relatedProblemId": "prob-lab3-cmrr",
        "stemMarkdown": (
            "**【课件数据处理 ③ & 老师课堂提问】** 比较实验 3 双端输入时射极分别接入 $V_3$ 恒流源与公共电阻 $R_{e1}=10\\,\\mathrm{k}\\Omega$ 两种情况下的"
            "直流差模电压放大倍数 $A_d$ 和直流共模电压放大倍数 $A_c$，并用恒流源动态等效电阻模型与实测/仿真数据给出物理阐释。\n\n"
            "![实验3 V3恒流源镜像对称仿真原理图](materials/sim-figures/lab3/Lab3_V3_DC_Zero_sch.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **直流差模放大倍数几乎相等**：实测 $V_3$ 尾 $A_{d,\\text{双}}=-32.78$、$R_{e1}$ 尾 $-32.60$；仿真 $V_3$ 尾 $-32.723$、$R_{e1}$ 尾 $-32.552$。原因是差模激励下两管集电极电流一增一减且大小相等，公共射极节点电位近似不动（交流虚地），尾部结构对差模通路几乎不起作用，且两尾静态电流相近（约 $1.12\\sim 1.18\\,\\mathrm{mA}$）。\n"
            "2. **直流共模放大倍数与 CMRR 悬殊**：\n"
            "   - $R_{e1}$ 尾的动态等效电阻即为静态阻值 $10\\,\\mathrm{k}\\Omega$，单端共模增益 $A_{c1}\\approx -\\dfrac{R_c}{2R_{e1}}=-0.50$（仿真 $-0.4903$，实测中心差分 $-0.50/-0.45$），单端 CMRR 仅约 $33.2$（$30.42\\,\\mathrm{dB}$，实测 $34.4$）；\n"
            "   - 换接处于放大区的 $V_3$ 恒流源（基极由 $62\\,\\mathrm{k}\\Omega/13\\,\\mathrm{k}\\Omega$ 固定分压、$R_{e2}=3\\,\\mathrm{k}\\Omega$）后，恒流源动态等效内阻 $r_{\\text{tail}}=\\Delta v_{\\text{tail}}/\\Delta i_{\\text{tail}}\\gg 10\\,\\mathrm{k}\\Omega$，大幅增强共模负反馈，仿真单端共模增益骤降至 $-0.00140$，单端 CMRR 高达 **$11689$（$81.36\\,\\mathrm{dB}$）**，共模抑制能力提升约 **$350$ 倍**（硬件受万用表 20 V 挡 $0.01\\,\\mathrm{V}$ 分辨力限制测得下界 $\\mathrm{CMRR}\\ge 327$ 即 $50.3\\,\\mathrm{dB}$）。"
        ),
        "pptPage": 5,
    },
    {
        "id": "L3-T02",
        "chapterId": "lab3",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件数据处理②④",
        "sourceLabel": "实验3 课件数据处理 ② & ④ · 单双端对比",
        "searchKeyword": "双端输入 单端输入 双端输出 单端输出 2倍关系",
        "stemMarkdown": (
            "**【课件数据处理 ② & ④】** 结合实验 3 实测与仿真数据：（1）比较双端输入 $(+0.1,-0.1)\\,\\mathrm{V}$ 与单端输入 $(+0.2,0)\\,\\mathrm{V}$ 时的输出电压并解释；"
            "（2）比较双端输出 $U_{od}$ 与单端输出 $U_{C1}/U_{C2}$ 的电压放大倍数关系并解释。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **双端输入 vs 单端输入**：两组输入拥有相同的差模分量 $U_{id}=0.2\\,\\mathrm{V}$，单端输入仅多出 $+0.1\\,\\mathrm{V}$ 共模分量。因差动电路对共模具有强抑制，两者双端输出高度接近：$V_3$ 尾实测分别为 $-6.56\\,\\mathrm{V}$ 与 $-6.57\\,\\mathrm{V}$（仅差 $10\\,\\mathrm{mV}$，仿真仅差 $+0.081\\,\\mathrm{mV}$）；$R_{e1}$ 尾实测为 $-6.52\\,\\mathrm{V}$ 与 $-6.48\\,\\mathrm{V}$（仿真差 $-11.98\\,\\mathrm{mV}$），且在 $R_{e1}$ 尾下该 $+0.1\\,\\mathrm{V}$ 共模会使两个单端集电极电位同步下移约 $50\\,\\mathrm{mV}$。\n"
            "2. **双端输出 vs 单端输出**：差模激励下两管集电极相对静态工作点产生等幅反相增量 $\\Delta U_{C1}=-\\Delta U_{C2}$，故双端输出 $\\Delta U_{od}=\\Delta U_{C1}-\\Delta U_{C2}=2\\Delta U_{C1}$，满足严格 2 倍关系 $|A_{d,\\text{双}}|=2|A_{d1}|=2|A_{d2}|$。实测 $V_3$ 尾 $A_{d1}=-16.35, A_{d2}=+16.50, A_{d,\\text{双}}=-32.78$；$1\\,\\mathrm{kHz}$ 交流单端实测 $A_{u1}=-16.63$ 也恰好是双端增益的一半。"
        ),
        "pptPage": 5,
    },
    {
        "id": "L3-T03",
        "chapterId": "lab3",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P97思考题1-3",
        "sourceLabel": "实验3 教材 P97（指导书 P49）思考题 1–3",
        "searchKeyword": "差动放大 优缺点 CMRR物理意义 集成运放前置级",
        "stemMarkdown": (
            "**【教材 P97 思考题 1–3 & 老师课堂提问】** 请依次完整回答：\n"
            "1. 差动直流放大器的优点和缺点各是什么？\n"
            "2. 共模抑制比 $\\mathrm{CMRR}$ 的物理意义是什么？实际工程中差动放大器有什么作用？\n"
            "3. 为什么大量集成运算放大器芯片总是将差动直流放大器做成第一级（前置输入级）？"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **优缺点**：\n"
            "   - **优点**：对称双管与高阻恒流尾源使温漂、电源波动与工频干扰转化为共模并相消，零点漂移与共模抑制能力极强；采用直接耦合可放大直流与极低频信号、省去大电容易于集成；单双端输入输出方式灵活。\n"
            "   - **缺点**：元件数量翻倍且对对称匹配要求苛刻（本实验 $1\\%$ 电阻失配即带来约 $55\\,\\mathrm{mV}$ 静态零偏，分立电路需调零电位器）；通常需 $\\pm$ 双电源供电；静态功耗约单管两倍，单端输出增益仅为双端一半。\n"
            "2. **CMRR 物理意义与工程作用**：$\\mathrm{CMRR}=|A_{ud}/A_{uc}|$ 及其分贝值 $20\\log_{10}\\mathrm{CMRR}$ 定量刻画电路放大有用差模信号与抑制无用共模干扰的分辨能力。工程上广泛用于电桥传感器、心电/脑电等强工频背景下的微弱信号提取、精密仪表放大器前置级以及高速差分接口。\n"
            "3. **集成运放必用作第一级的原因**：硅片光刻难以制作大容量耦合电容，只能采用直接耦合，且同片紧邻制造的差分对管参数与温度环境高度一致；前置级直面微弱信号与强共模干扰共存场景，将其置于第一级可在干扰被后级放大前优先抑制共模并放大差模，同时自然提供 $(u_+-u_-)$ 双输入端以支持深度负反馈。"
        ),
        "pptPage": 5,
    },
    {
        "id": "L3-T04",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验3 老师课堂原话 · 单端共模抑制原理",
        "searchKeyword": "单端输出 共模抑制 公共射极 负反馈",
        "stemMarkdown": (
            "**【老师课堂提问】** 如果实验 3 不采用双端相减输出，而是只取左侧 $C_1$ 对地单端输出，此时两管无法互相抵消，为什么单边输出仍然具有初步的共模抑制作用？"
        ),
        "options": [
            {"key": "A", "text": "公共射极尾部的高阻（$R_{e1}$ 或 $V_3$）构成共模负反馈：两基极同步上升时射极电位同步跟随上升，显著压缩每管净输入增量 $\\Delta u_{BE}=\\Delta u_B-\\Delta u_E$"},
            {"key": "B", "text": "因为单端输出时 $V_2$ 自动进入截止状态吸收了全部共模电流"},
            {"key": "C", "text": "因为 $R_{b1}=510\\,\\Omega$ 把全部共模直流电压衰减到了零"},
            {"key": "D", "text": "因为集电极电阻 $R_{c1}$ 对直流共模信号呈现开路"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "共模激励下两管射极电流同向叠加流经尾部公共阻抗，等效于每边各自串联了 $2R_{\\text{tail}}$ 的负反馈电阻，从而将单端共模增益压低至 $|A_{c1}|\\approx R_c/(2R_{\\text{tail}}+r_e)$。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L3-T05",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验3 老师课堂原话 · 纯共模接线方法",
        "searchKeyword": "纯共模 一拖二 双源误差 寄生差模",
        "stemMarkdown": (
            "**【老师课堂提问】** 测实验 3 直流共模增益时，为什么老师明确不推荐用两台独立电源分别设 $+0.1\\,\\mathrm{V}$ 驱动两边，而必须用单台直流源「一拖二」同时接入 $U_{i1}$ 与 $U_{i2}$？"
        ),
        "options": [
            {"key": "A", "text": "两台源哪怕相差 $10\\,\\mathrm{mV}$ 就会混入寄生差模分量，经约 $-33$ 倍差模放大产生约 $330\\,\\mathrm{mV}$ 虚假输出，彻底淹没真实的微弱共模响应"},
            {"key": "B", "text": "两台独立电源接在两个基极上会发生电源对地硬短路"},
            {"key": "C", "text": "一拖二可以把共模输入电压自动翻倍变成 $+0.2\\,\\mathrm{V}$"},
            {"key": "D", "text": "单台源一拖二能让 $V_3$ 恒流源自动进入饱和区"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "差动放大器差模增益远大于共模增益，极微小的双源不一致性就会通过 $A_d\\cdot\\Delta u_{id}$ 放大数十倍，完全掩盖真实的共模输出；单源一分二才能严格保证 $u_{i1}=u_{i2}$。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L3-T06",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验3 老师课堂原话 · 交流表格隐藏空",
        "searchKeyword": "交流单端 150mVpp 50Ω 510Ω 136.6mVpp",
        "relatedProblemId": "prob-lab3-ac",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 3 测 $1\\,\\mathrm{kHz}$ 交流单端输入单端输出时，信号发生器高阻挡设定 $150\\,\\mathrm{mV_{pp}}$，老师提醒「板端实际输入一定比 $150\\,\\mathrm{mV}$ 小不少」。"
            "已知信号源内阻 $R_s=50\\,\\Omega$、板端基极接地电阻 $R_{b1}=510\\,\\Omega$，板端理论分压值与示波器实测值分别为多少？\n\n"
            "![实验3 V3尾1kHz交流单端仿真波形](materials/sim-figures/lab3/Lab3_V3_AC_1kHz_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "理论 $136.6\\,\\mathrm{mV_{pp}}$，硬件实测 $136.2\\,\\mathrm{mV_{pp}}$（仿真 $136.41\\,\\mathrm{mV_{pp}}$），按板端实测算得 $A_{u1}=-16.63$"},
            {"key": "B", "text": "理论 $75.0\\,\\mathrm{mV_{pp}}$，硬件实测 $74.8\\,\\mathrm{mV_{pp}}$"},
            {"key": "C", "text": "理论 $150.0\\,\\mathrm{mV_{pp}}$，示波器偏小只是探头衰减误差"},
            {"key": "D", "text": "理论 $100.0\\,\\mathrm{mV_{pp}}$，因高阻挡固定折半"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "信号发生器内阻 $50\\,\\Omega$ 与板端 $R_{b1}=510\\,\\Omega$ 串联分压：\n"
            "$$U_{i1,\\mathrm{pp}}=150\\times\\frac{510}{50+510}=136.6\\,\\mathrm{mV_{pp}}$$\n"
            "硬件实测 $136.2\\,\\mathrm{mV_{pp}}$、输出 $2.265\\,\\mathrm{V_{pp}}$，得 $A_{u1}=-16.63$，相对仿真 $-16.610$ 仅差 $+0.12\\%$。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L3-T07",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验3 老师课堂原话 · 双电源与调零规范",
        "searchKeyword": "±12V串联 调零 5mV 银色导线 带载校准",
        "relatedProblemId": "prob-lab3-zero",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 3 搭建 $\\pm 12\\,\\mathrm{V}$ 电源、选择导线及进行直流调零时，以下哪一项操作完全符合老师课堂规范？"
        ),
        "options": [
            {"key": "A", "text": "双路隔离电源左负接右正做公共 GND，带载实测校准至 $\\pm 12\\,\\mathrm{V}$；优先用银色头导线；200 mV 挡慢调 $R_p$ 使 $|U_{od}(0)|\\le 5\\,\\mathrm{mV}$（两管 $U_{CQ}$ 仍约 $6.2\\sim 6.4\\,\\mathrm{V}$）"},
            {"key": "B", "text": "空载调好直流源后再接入电路，优先用金色头导线，调零时把 $U_{CQ1}$ 与 $U_{CQ2}$ 对地都调成 $0\\,\\mathrm{V}$"},
            {"key": "C", "text": "把 $R_{e1}$ 与 $V_3$ 同时接通以叠加更大尾电流"},
            {"key": "D", "text": "直接把实验箱内置单电源正负极同时接到 $+12\\,\\mathrm{V}$ 和 $-12\\,\\mathrm{V}$ 端"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "带载校准可避免接入负载后的输出跌落；银色插头接触紧固不易飘移；调零指的是令差分压差 $U_{C1}-U_{C2}$ 落入 $\\pm 5\\,\\mathrm{mV}$ 内，而两管集电极对地静态电位依然保持在 $6.2\\sim 6.4\\,\\mathrm{V}$。"
        ),
        "pptPage": 6,
    },

    # ---------- Lab 3: Report-Writing Decomposed Questions ----------
    {
        "id": "L3-R01",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §4.2 · 1% 负载失配仿真分析",
        "searchKeyword": "1%失配 Rc1 10.1kΩ 静态零偏 56.8mV 中心差分",
        "stemMarkdown": (
            "在实验 3 Multisim $1\\%$ 失配仿真中（令 $R_{c1}=10.1\\,\\mathrm{k}\\Omega, R_{c2}=10.0\\,\\mathrm{k}\\Omega$），"
            "$V_3$ 恒流源尾下零输入输出为 $-56.757\\,\\mathrm{mV}$，正共模 $+0.1\\,\\mathrm{V}$ 下为 $-56.757\\,\\mathrm{mV}$，负共模 $-0.1\\,\\mathrm{V}$ 下为 $-56.756\\,\\mathrm{mV}$。"
            "这组数据揭示的核心结论是？"
        ),
        "options": [
            {"key": "A", "text": "$1\\%$ 电阻公差会引入约 $-56.8\\,\\mathrm{mV}$ 静态失调零偏，但 $V_3$ 尾共模斜率仅 $-6\\times 10^{-6}$；必须用正负中心差分 $A_c^{\\pm}$ 剥离静态零偏才能准确测得共模抑制比"},
            {"key": "B", "text": "说明 $V_3$ 恒流源在 $1\\%$ 失配时彻底失去共模抑制能力"},
            {"key": "C", "text": "说明该电路的双端共模增益高达 $-0.568$"},
            {"key": "D", "text": "说明差模放大倍数也同步下降了 $56.8\\%$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "静态零偏是直流截距而非共模斜率；若直接把单点读数 $-56.8\\,\\mathrm{mV}$ 除以 $+0.1\\,\\mathrm{V}$ 会错算出巨大假共模增益，而中心差分 $[U_{\\text{out}}(+0.1)-U_{\\text{out}}(-0.1)]/0.2$ 自动抵消静态零偏，真实还原 $V_3$ 尾的超高共模抑制能力。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L3-R02",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §5.1 · 18 组静态电位与未接入态 V3",
        "searchKeyword": "Re1尾 V3未接入 UCEQ=0V 静态表",
        "stemMarkdown": (
            "在实验 3 硬件测得 18 组静态电位中，当采用 $R_{e1}=10\\,\\mathrm{k}\\Omega$ 尾部（$V_3$ 集电极悬空未接入差分对）时，"
            "实测 $V_3$ 三极电位为 $U_{BQ}=-10.60\\,\\mathrm{V}, U_{CQ}=-11.25\\,\\mathrm{V}, U_{EQ}=-11.25\\,\\mathrm{V}$；而切入 $V_3$ 恒流源尾后 $V_3$ 变为 $U_{BQ}=-7.90\\,\\mathrm{V}, U_{CQ}=-0.727\\,\\mathrm{V}, U_{EQ}=-8.50\\,\\mathrm{V}$。"
            "关于这两态的判断正确的是？"
        ),
        "options": [
            {"key": "A", "text": "未接入时 $V_3$ 无集电极电流通道而呈 $U_{CEQ}=0\\,\\mathrm{V}$ 饱和/空闲态；接入后 $U_{BEQ}=0.60\\,\\mathrm{V}, U_{CEQ}=7.773\\,\\mathrm{V}, I_{CQ}=1.177\\,\\mathrm{mA}$，正常工作在恒流放大区"},
            {"key": "B", "text": "未接入时 $U_{CEQ}=0\\,\\mathrm{V}$ 说明 $V_3$ 三极管已击穿短路"},
            {"key": "C", "text": "接入后 $U_{CQ}=-0.727\\,\\mathrm{V}$ 说明 $V_3$ 发射结反偏截止"},
            {"key": "D", "text": "两态下 $V_3$ 均流过 $1.18\\,\\mathrm{mA}$ 集电极电流"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "仅当将公共射极跳线接至 $V_3$ 集电极时，$V_3$ 才从差分对两管汇流 $1.177\\,\\mathrm{mA}$ 并呈现 $U_{CEQ}=7.773\\,\\mathrm{V}$ 的典型恒流放大工作状态。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L3-R03",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §1.1 & §5.1 · 电位器阻值与二极管挡检查",
        "searchKeyword": "Rp 500Ω 470Ω 18组 二极管挡 V1 V2 V3",
        "stemMarkdown": (
            "实验 3 硬件蓝板上射极调零电位器 $R_p$ 标印值为 $500\\,\\Omega$（旧课件印作 $470\\,\\Omega$），"
            "且 3 只 9013 三极管二极管挡 18 组测量结果中正偏压降均在 $0.704\\sim 0.706\\,\\mathrm{V}$、反向 E-B 与 C-B 全部为 `OL`。在 Multisim 对称基准仿真中 $R_p$ 如何建模？"
        ),
        "options": [
            {"key": "A", "text": "置对称中点拆分为两只相等电阻 $R_{p1}=R_{p2}=250\\,\\Omega$，保证理想镜像零偏"},
            {"key": "B", "text": "直接用导线短路替代 $R_p$，否则无法算出差模增益"},
            {"key": "C", "text": "将 $R_p$ 全部放在 $V_1$ 一侧（$500\\,\\Omega$）而 $V_2$ 侧取 $0\\,\\Omega$"},
            {"key": "D", "text": "删掉 $R_p$ 并把 $R_{b1},R_{b2}$ 改为 $10\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "理想调零状态对应电位器滑动触点位于正中，即每边发射极各串入 $R_p/2=250\\,\\Omega$，这与理论差模公式分母中的 $(1+\\beta)R_p/2$ 精确对应。"
        ),
        "pptPage": 10,
    },
    {
        "id": "L3-R04",
        "chapterId": "lab3",
        "type": "解答题",
        "score": "8分",
        "sourceLabel": "实验3 报告 §6 · 三方对照误差总结",
        "searchKeyword": "实验3 报告撰写 误差分析 表9 量化分辨率",
        "stemMarkdown": (
            "**【课件数据处理 ① · 报告撰写拆解】** 依据实验 3 报告表 9，总结理论、仿真与硬件实测三方数据的吻合度，并写出导致各项微小误差的四个具体物理与仪器原因。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **三方高度吻合**：$V_3$ 静态 $U_{CQ}$ 实测 $6.22\\,\\mathrm{V}$ vs 仿真 $6.261\\,\\mathrm{V}$（$-0.65\\%$）；$R_{e1}$ 静态 $6.39\\,\\mathrm{V}$ vs $6.405\\,\\mathrm{V}$（$-0.23\\%$）；$V_3$ 双端差模实测 $-32.78$ vs 仿真 $-32.72$（$+0.18\\%$）；$R_{e1}$ 双端差模 $-32.60$ vs $-32.55$（$+0.15\\%$）；交流单端实测 $-16.63$ vs 仿真 $-16.61$（$+0.12\\%$）。\n"
            "2. **四项误差来源**：\n"
            "   - **数字万用表量化分辨力**：20 V 直流挡测约 $6.22\\,\\mathrm{V}$ 集电极电压时分辨力为 $0.01\\,\\mathrm{V}$，掩盖了 $V_3$ 尾仅约 $0.28\\,\\mathrm{mV}$ 的真实共模变化；\n"
            "   - **分立元件失配与电阻公差**：如 $1\\%$ 负载失配可产生约 $55\\,\\mathrm{mV}$ 静态失调，并影响双端实测共模残差；\n"
            "   - **信号源 $50\\,\\Omega$ 内阻分压**：与 $R_{b1}=510\\,\\Omega$ 分压使 $150\\,\\mathrm{mV_{pp}}$ 设定在板端实得 $136.2\\,\\mathrm{mV_{pp}}$；\n"
            "   - **温漂与接触电阻**：分立三极管环境温差与导线接点微电阻带来毫伏级漂移。"
        ),
        "pptPage": 5,
    },
]

LAB4_QUESTIONS = [
    # ---------- Lab 4: Teacher Oral, Slide, Textbook & Extension Questions ----------
    {
        "id": "L4-T01",
        "chapterId": "lab4",
        "type": "解答题",
        "score": "12分",
        "isTeacherPicked": True,
        "teacherPickGroup": "ppt_end_hw",
        "teacherPickBadge": "老师预告核心拓展题",
        "sourceLabel": "实验4 课件思考题2 · 老师课堂提前打预防针",
        "searchKeyword": "电流串联负反馈 |Auf|≈2 双前提失效 Ce2上移 970Ω 浮地测量 171.1kΩ",
        "relatedProblemId": "prob-lab4-csfb",
        "stemMarkdown": (
            "**【实验 4 拓展设计题 & 老师课堂预告】** 断开原电压串联反馈支路，自行设计负载 $R_L=2\\,\\mathrm{k}\\Omega$ 接法与反馈结构，"
            "使纯分立两级晶体管电路满足**电流串联负反馈**组态且 $|A_{uf}|\\approx 2$。\n\n"
            "> 老师课堂原话预告：“如果你这个实验做的是对的，你一定会出现问题……按书上理论公式算出来的结果和实测一定不一样，因为里面某些前提不成立。”\n\n"
            "请按报告五节要求完整回答：（1）电路改造方案与静态点验证；（2）初版为何仅得 $1.637$（偏低 $18.1\\%$）的双假设失效机理；"
            "（3）两步修复措施与修正后验证数据；（4）浮地负载测量的 $3u_i$ 陷阱。\n\n"
            "![实验4 电流串联修正版电路](materials/sim-figures/lab4/Lab4_06_CSFB_Corrected_Gain2_sch.png)\n"
            "![实验4 电流串联修正版波形](materials/sim-figures/lab4/Lab4_06_CSFB_Corrected_Gain2_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **电路改造方案**：移除原 $R_f$，将 $R_L=2\\,\\mathrm{k}\\Omega$ 浮地串接在输出端 D 与隔直电容 $C_f=10\\,\\mu\\mathrm{F}$ 之间，$C_f$ 下端回接第一级发射极 $\\mathrm{E}_1$，形成经负载电流 $i_L$ 采样回送 $\\mathrm{E}_1$ 的跨级交流电流串联负反馈；因 $C_3,C_f$ 隔直，两级静态工作点与原电路完全一致。\n"
            "2. **两条教科书假设同时失效（回应老师预防针）**：精确模型为 $u_f=(i_L+i_{e1})R_{e1}$、$A_{uf}=\\dfrac{A_g R_L}{1+A_g R_{e1}}$。若按简化式 $|A_{uf}|\\approx R_L/R_{e1}=2$ 初选 $R_{e1}=1\\,\\mathrm{k}\\Omega$：\n"
            "   - **前提 1 失效（深度负反馈破坏）**：$R_{e1}$ 增至 $1\\,\\mathrm{k}\\Omega$ 使第一级增益暴跌至约 $1.7$ 倍，叠加第二级未旁路 $R_{e2}=130\\,\\Omega$ 后，环路增益 $A_g F_{iu}$ 远未满足 $\\gg 1$；\n"
            "   - **前提 2 失效（$i_{e1}$ 不可忽略）**：低开环增益下第一级发射极自身电流 $i_{e1}$ 与 $i_L$ 同量级，其在 $R_{e1}$ 上产生的额外压降进一步削弱净输入，最终初版实得 $|A_{uf}|=1.6371$，较目标 $2$ 偏低 $18.1\\%$。\n"
            "3. **两步精准修复与 6 工况验证**：将第二级旁路电容 $C_{e2}=100\\,\\mu\\mathrm{F}$ 上移至 $\\mathrm{E}_2$ 旁路全部 $1.13\\,\\mathrm{k}\\Omega$（直流 $Q_2$ 零变化，开环跨导跃升约 $6$ 倍重建深度负反馈），并将第一级射极电阻重配为 $R_{e1}=970\\,\\Omega, R'_{e1}=830\\,\\Omega$（总直流 $1.8\\,\\mathrm{k}\\Omega$ 不变）。修正版测得 $|u_L/u_i|=2.0024$（误差 $+0.12\\%$）；$R_L$ 在 $1\\,\\mathrm{k}\\Omega\\sim 3\\,\\mathrm{k}\\Omega$ 变化 3 倍而跨导仅降 $1.15\\%$，反推闭环输出电阻高达 **$171.1\\,\\mathrm{k}\\Omega$**（较开环提升 $86$ 倍）；短路 $1\\,\\Omega$ 时 $u_f=20.15\\,\\mathrm{mV}\\ne 0$ 反馈仍在，开路 $10\\,\\mathrm{M}\\Omega$ 时增益回归 $164.55$ 反馈彻底消失，确证为电流反馈。\n"
            "4. **浮地测量陷阱**：$R_L$ 两端均不接地且下端 $\\mathrm{FB}$ 电位约等于 $u_i$，若单端对地测 D 点会误得 $u_D=u_L+u_{\\mathrm{FB}}\\approx 3u_i$（仿真 $3.0034$），必须差分跨测 $u_L=u_D-u_{\\mathrm{FB}}$。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-T02",
        "chapterId": "lab4",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件数据处理②",
        "sourceLabel": "实验4 课件数据处理 ② · Auf 与 Fuu 理论验证",
        "searchKeyword": "Auf Fuu 0.09091 反馈负载效应 2.2kΩ 9.124 9.204",
        "relatedProblemId": "prob-lab4-loading",
        "stemMarkdown": (
            "**【课件数据处理 ②】** 根据实验 4 电压串联负反馈电路参数（$R_{e1}=200\\,\\Omega, R_f=2\\,\\mathrm{k}\\Omega$），"
            "列出 $A_{uf}$ 与 $F_{uu}$ 的理论关系，并结合硬件实测与 Multisim 仿真数据说明：为什么直接代入空载 $A_u$ 会高估闭环增益约 $7\\%$，如何通过拆环负载效应修正把误差降到 $1\\%$ 以内？"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **基本理论关系**：反馈系数 $F_{uu}=\\dfrac{R_{e1}}{R_f+R_{e1}}=\\dfrac{200}{2200}=0.09091$，闭环基本式 $A_{uf}=\\dfrac{A_u}{1+A_u F_{uu}}$。\n"
            "2. **忽略反馈负载为何偏高**：硬件空载 $A_u=99.41$ 直接代入得 $D=10.037, A_{uf}=9.904$，比实测 $9.204$ 偏高 $+7.6\\%$（仿真侧 $9.960$ vs $9.308$，偏高 $+7.0\\%$）。根源在于反馈网络 $R_f+R_{e1}=2.2\\,\\mathrm{k}\\Omega$ 并联在末级开环输出电阻 $R_o\\approx 1.89\\,\\mathrm{k}\\Omega$ 上，消耗了近一半开环增益，不能当作理想无载采样。\n"
            "3. **计入 $2.2\\,\\mathrm{k}\\Omega$ 负载效应修正**：将反馈支路归入基本放大器负载，得有效开环增益 $A'_u=A_u\\dfrac{2.2}{2.2+R_o}$：\n"
            "   - 硬件侧：$A'_u=53.51, D'=5.865$，修正理论 $A_{uf}=9.124$，相对实测 $9.204$ 误差骤降至 **$-0.87\\%$**；\n"
            "   - 仿真侧：$A'_u=55.39, D'=6.036$，修正理论 $A_{uf}=9.178$，相对仿真 $9.308$ 误差降至 **$-1.40\\%$**。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-T03",
        "chapterId": "lab4",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件数据处理③ & 指导书题1",
        "sourceLabel": "实验4 课件数据处理 ③ & 指导书 P45 思考题 1",
        "searchKeyword": "电压串联负反馈 带负载能力 92.25% 93.17% 优缺点",
        "relatedProblemId": "prob-lab4-vsfb",
        "stemMarkdown": (
            "**【课件数据处理 ③ & 教材 P91 思考题 1】** 结合实验 4 四工况实测数据，分析加入跨级电压串联负反馈后对 $A_{uf}$、增益稳定性及带负载能力的影响，"
            "并全面概括负反馈对放大电路性能的好处与缺点。\n\n"
            "![实验4 闭环带载1993Ω仿真波形](materials/sim-figures/lab4/Lab4_04_CL_Loaded_1993_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **实验 4 实测数据验证**：\n"
            "   - 空载增益由 $99.412$ 降至 $9.204$（降 $90.74\\%$），但硬件相对仿真偏差由开环空载 $-5.68\\%$ 收敛至闭环带载 $-0.47\\%$，增益稳定性极大提升；\n"
            "   - 归一化输出电阻由开环 $1886.8\\,\\Omega$ 降至闭环 $146.1\\,\\Omega$（降幅 **$92.25\\%$**）；\n"
            "   - 接入实测负载 $R_L=1993\\,\\Omega$ 后，开环输出保持率仅 $51.37\\%$，闭环保持率跃升至 **$93.17\\%$**，带负载能力极大增强。\n"
            "2. **负反馈的好处**：稳定闭环增益、按组态定向改善输入输出电阻、展宽通频带（$f_{Hf}\\approx D f_H, f_{Lf}\\approx f_L/D$）、抑制放大器内部非线性失真与内部噪声。\n"
            "3. **负反馈的缺点**：牺牲了大量开环增益；多级深度负反馈在高频附加相移累积到 $180^\\circ$ 且环路增益仍 $\\ge 1$ 时会引发高频峰化甚至自激振荡。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-T04",
        "chapterId": "lab4",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件思考题1 / 教材P91题2",
        "sourceLabel": "实验4 课件思考题 1 & 指导书 P45 思考题 2",
        "searchKeyword": "Re1 Re2 局部电流串联负反馈 跨级负反馈",
        "stemMarkdown": (
            "**【课件思考题 1 & 指导书 P45 思考题 2】** 实验 4 电路中的 $R_{e1}=200\\,\\Omega$ 和 $R_{e2}=130\\,\\Omega$ 是负反馈电阻吗？为什么？"
            "它们与 $R'_{e1}=1.6\\,\\mathrm{k}\\Omega, R'_{e2}=1.0\\,\\mathrm{k}\\Omega$ 以及跨级支路 $R_f$--$C_f$ 在功能上有何区别？"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **是负反馈电阻**：未旁路的 $R_{e1}=200\\,\\Omega$ 与 $R_{e2}=130\\,\\Omega$ 串联在两只晶体管的交直流发射极回路中，构成各自的**本级局部电流串联负反馈**。当射极电流 $i_e$ 增大时，压降 $u_e=i_e R_e$ 抬高，削弱净输入 $u_{be}=u_b-u_e$，反向抑制集电极电流继续增大。\n"
            "2. **与旁路段及跨级支路的区别**：\n"
            "   - $R'_{e1}=1.6\\,\\mathrm{k}\\Omega$ 与 $R'_{e2}=1.0\\,\\mathrm{k}\\Omega$ 被 $100\\,\\mu\\mathrm{F}$ 电容（$1\\,\\mathrm{kHz}$ 容抗仅 $1.59\\,\\Omega$）交流旁路，主要提供**直流负反馈**稳定静态工作点；\n"
            "   - 跨级 $R_f=2\\,\\mathrm{k}\\Omega$ 与 $C_f=10\\,\\mu\\mathrm{F}$ 构成**跨两级交流电压串联负反馈**，实验所称“开环”与“闭环”专指该跨级支路的断开与闭合。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-T05",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验4 课堂录音 Part01 · 反馈组态选型",
        "searchKeyword": "四种组态 稳定电压 稳定电流 串联 并联",
        "stemMarkdown": (
            "**【老师课堂提问】** 在实际电路设计中，决定引入电压反馈还是电流反馈、串联反馈还是并联反馈的工程依据是什么？"
        ),
        "options": [
            {"key": "A", "text": "希望负载电压稳定选电压反馈（降低 $R_o$），希望负载电流随负载变化保持恒定选电流反馈（提高 $R_o$）；希望提高输入电阻选串联，希望降低输入电阻选并联"},
            {"key": "B", "text": "由电源电压高低决定：高于 $10\\,\\mathrm{V}$ 选电压反馈，低于 $10\\,\\mathrm{V}$ 选电流反馈"},
            {"key": "C", "text": "由晶体管型号决定：NPN 只能用电压串联，PNP 只能用电流并联"},
            {"key": "D", "text": "四种组态对输入电阻和输出电阻的影响完全相同，只需看布线是否方便"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "输出采样方式决定稳定对象与输出阻抗走向（电压采样稳压降 $R_o$，电流采样稳流升 $R_o$）；输入混合方式决定输入阻抗走向（串联比较升 $R_i$，并联比较降 $R_i$）。"
        ),
        "pptPage": 5,
    },
    {
        "id": "L4-T06",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验4 课堂录音 Part01 · 运放高开环增益意义",
        "searchKeyword": "运放 开环增益极大 深度负反馈 牺牲增益换性能",
        "stemMarkdown": (
            "**【老师课堂提问】** 既然工程中很少直接开环使用集成运放，为什么芯片设计者依然要把运放开环增益设计得极大（如 $10^5\\sim 10^6$ 倍）？"
        ),
        "options": [
            {"key": "A", "text": "预先留足巨大增益裕量，以便引入深度负反馈牺牲开环增益来换取极高的闭环稳定性、低失真、宽频带与理想阻抗，同时仍保有足够的闭环增益"},
            {"key": "B", "text": "只是半导体光刻工艺的副产品，无法做小"},
            {"key": "C", "text": "为了在开环状态下直接线性放大 $1\\,\\mathrm{V}$ 的正弦信号"},
            {"key": "D", "text": "为了提高运放的静态直流功耗"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "深度负反馈（$1+AF\\gg 1$）让闭环增益仅取决于高精度外部无源电阻网络（$A_f\\approx 1/F$），极大开环增益正是实现这一工程红利的前提。"
        ),
        "pptPage": 5,
    },
    {
        "id": "L4-T07",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验4 课堂录音 Part01 · 20mVpp 测量两步法",
        "searchKeyword": "20mVpp 四板斧 Function精调 8.95mV/div 量化误差",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 4 输入信号仅 $20\\,\\mathrm{mV_{pp}}$，用四板斧把波形压细后，为什么老师还强调要用示波器 Function 切换精调把垂直灵敏度调小让波形尽量纵向展开？"
        ),
        "options": [
            {"key": "A", "text": "先靠四板斧消除 $4\\sim 5\\,\\mathrm{mV}$ 随机噪声虚高，再纵向展开波形（实测 $8.95\\,\\mathrm{mV/div}$）充分利用 ADC 垂直满量程，大幅压缩垂直量化误差"},
            {"key": "B", "text": "垂直档位越小，示波器内部会把信号放大后再送回实验板"},
            {"key": "C", "text": "不调精调档位示波器无法打开 Average 256"},
            {"key": "D", "text": "只是为了让拍照时屏幕色彩更鲜艳，对精度无影响"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "数字示波器 ADC 垂直位数固定（如 8 bit）：若 $20\\,\\mathrm{mV_{pp}}$ 信号被压扁在不到 1 格内，量化步进带来的读数相对误差极大；在不削顶前提下用精调档位铺满纵向屏幕可使读数最精确。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L4-T08",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂新增要求",
        "sourceLabel": "实验4 课堂录音 Part02 · RL 实测要求",
        "searchKeyword": "断电隔离 实测 RL 1993Ω",
        "stemMarkdown": (
            "**【老师课堂新增要求】** 实验 4 测量外接负载电阻 $R_L$ 真实阻值（实测 $1993\\,\\Omega$）的正确万用表操作条件是？"
        ),
        "options": [
            {"key": "A", "text": "必须在断电且与电路其他支路完全隔离的条件下用万用表欧姆挡实测，避免在路并联分流与带电损表"},
            {"key": "B", "text": "在通电并接入 $20\\,\\mathrm{mV_{pp}}$ 正弦信号时直接跨接测欧姆值"},
            {"key": "C", "text": "直接按电阻色环标注的 $2000\\,\\Omega$ 录入，不需要实测"},
            {"key": "D", "text": "用示波器探头直流耦合挡测出电阻值"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "断电隔离实测得 $R_L=1993\\,\\Omega$（相对 $2\\,\\mathrm{k}\\Omega$ 偏差 $-0.35\\%$），将其代入归一化输出电阻公式才能确保开闭环 $R_o$ 对比严谨准确。"
        ),
        "pptPage": 4,
    },

    # ---------- Lab 4: Report-Writing Decomposed Questions ----------
    {
        "id": "L4-R01",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §3.1 · 瞬时极性法判别",
        "searchKeyword": "瞬时极性法 电压串联负反馈 同相 E1",
        "stemMarkdown": (
            "对实验 4 跨级反馈支路（输出端 D 经 $R_f=2\\,\\mathrm{k}\\Omega, C_f=10\\,\\mu\\mathrm{F}$ 引回第一级发射极 $\\mathrm{E}_1$）应用瞬时极性法，"
            "设 $u_i$（$B_1$）瞬时为正（$+$），则 $C_1/B_2$、输出端 D 及反馈至 $\\mathrm{E}_1$ 的瞬时极性依次为？"
        ),
        "options": [
            {"key": "A", "text": "$C_1(-)$、$D(+)$、$E_1(+)$；因 $u_{be1}=u_{b1}-u_{e1}$ 减小，判为跨级交流电压串联负反馈"},
            {"key": "B", "text": "$C_1(+)$、$D(-)$、$E_1(-)$；判为电压串联正反馈"},
            {"key": "C", "text": "$C_1(-)$、$D(-)$、$E_1(-)$；判为电流并联负反馈"},
            {"key": "D", "text": "$C_1(+)$、$D(+)$、$E_1(-)$；判为电流串联正反馈"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "两级共射连续两次反相使 D 点与 $B_1$ 同相（$+$），经 $R_f$--$C_f$ 引回 $\\mathrm{E}_1$ 抬高 $u_{e1}$ 从而削弱净输入 $u_{be1}$，构成典型的跨级电压串联负反馈。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L4-R02",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §8.3 · 电流串联输出短路与开路判别",
        "searchKeyword": "短路判别 开路判别 1Ω 10MΩ 电流反馈",
        "stemMarkdown": (
            "在实验 4 拓展题电流串联负反馈电路中，为验证其确属“电流反馈”而非“电压反馈”，在 Multisim 中分别令负载 $R_L=1\\,\\Omega$（近似短路）和 $R_L=10\\,\\mathrm{M}\\Omega$（近似开路）。"
            "仿真结果与判定依据完全正确的是？"
        ),
        "options": [
            {"key": "A", "text": "短路 $1\\,\\Omega$ 时 $U_{L,\\mathrm{pp}}\\approx 0$ 但反馈电压 $U_{f,\\mathrm{pp}}=20.15\\,\\mathrm{mV}\\ne 0$ 反馈仍存；开路 $10\\,\\mathrm{M}\\Omega$ 时 $i_L\\to 0$、增益暴涨至 $164.55$ 反馈彻底消失，确证为电流反馈"},
            {"key": "B", "text": "短路 $1\\,\\Omega$ 时反馈电压归零、开路 $10\\,\\mathrm{M}\\Omega$ 时反馈最强，确证为电流反馈"},
            {"key": "C", "text": "无论短路还是开路，跨导 $G_m$ 始终保持 $1.0\\,\\mathrm{mA/V}$"},
            {"key": "D", "text": "短路与开路都会使输出电压 $u_D$ 严格保持在 $2u_i$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "输出短路法（令 $u_L=0$）下反馈信号 $u_f$ 不归零即为电流反馈；输出开路法（令 $i_L=0$）下反馈消失、电路回归开环高增益（$164.55$），双面印证该拓展拓扑严格为电流串联负反馈。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-R03",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §8.4 · 电流串联浮地节点电位",
        "searchKeyword": "浮地 uD uL uFB 3倍 2倍 测量陷阱",
        "stemMarkdown": (
            "在实验 4 拓展题修正方案（$|u_L/u_i|=2.0024, R_L=2\\,\\mathrm{k}\\Omega$）中，输入 $U_{i,\\mathrm{pp}}=20.17\\,\\mathrm{mV}$。"
            "若将示波器单端探头直接对地测量输出节点 D（不跨测 $R_L$ 两端），测得的峰峰值及比值 $|u_D/u_i|$ 约为多少？"
        ),
        "options": [
            {"key": "A", "text": "约 $60.58\\,\\mathrm{mV_{pp}}$，$|u_D/u_i|\\approx 3.003$（因 $u_D=u_L+u_{\\mathrm{FB}}\\approx 2u_i+u_i$）"},
            {"key": "B", "text": "约 $40.39\\,\\mathrm{mV_{pp}}$，$|u_D/u_i|\\approx 2.002$"},
            {"key": "C", "text": "约 $20.15\\,\\mathrm{mV_{pp}}$，$|u_D/u_i|\\approx 1.000$"},
            {"key": "D", "text": "约 $0\\,\\mathrm{mV_{pp}}$，因 D 点为交流虚地"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "深度负反馈强制 $\\mathrm{FB}$ 节点电位紧跟输入 $u_i$（$20.15\\,\\mathrm{mV_{pp}}$），浮地负载 $R_L$ 串联叠加其上，故 D 点对地电压达 $60.58\\,\\mathrm{mV_{pp}}$（$3.003u_i$），而真正加在负载上的压降 $u_L=u_D-u_{\\mathrm{FB}}=40.39\\,\\mathrm{mV_{pp}}$（$2.0024u_i$）。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-R04",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §8.4 · 修复电流串联不改 Q 点",
        "searchKeyword": "Ce2上移 Re1 970Ω R'e1 830Ω 直流总阻 1.8kΩ",
        "stemMarkdown": (
            "在实验 4 拓展题修复方案中，为了重建深度负反馈并精确命中 $|A_{uf}|=2.00$，同时确保两级静态工作点与原电路完全一致，正确的元件改动是？"
        ),
        "options": [
            {"key": "A", "text": "将 $C_{e2}=100\\,\\mu\\mathrm{F}$ 上移至 $\\mathrm{E}_2$ 旁路全部 $1.13\\,\\mathrm{k}\\Omega$ 交流射极电阻，并将第一级射极电阻重配为 $R_{e1}=970\\,\\Omega, R'_{e1}=830\\,\\Omega$（保持直流总阻 $1.8\\,\\mathrm{k}\\Omega$ 不变）"},
            {"key": "B", "text": "拆除 $R_{e2}$ 与 $R'_{e2}$ 直接把 $T_2$ 发射极接地，同时把电源电压升至 $24\\,\\mathrm{V}$"},
            {"key": "C", "text": "把 $R_L$ 改大到 $4\\,\\mathrm{k}\\Omega$ 以凑出 $2$ 倍增益"},
            {"key": "D", "text": "去掉隔直电容 $C_f$ 使直流电流直接经 $R_L$ 回流第一级"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "电容 $C_{e2}$ 在直流下开路，上移至 $\\mathrm{E}_2$ 完全不改变 $Q_2$ 却让第二级开环增益提升约 $6$ 倍；$R_{e1}+R'_{e1}=970+830=1800\\,\\Omega$ 同样保持 $Q_1$ 毫厘不变，并精确抵消残余 $i_{e1}$ 与有限环路增益效应。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-R05",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §6.1 · 闭环输出电阻数值",
        "searchKeyword": "开环输出电阻 1886.8Ω 闭环输出电阻 146.1Ω 降幅 92.25%",
        "stemMarkdown": (
            "实验 4 硬件四工况实测中（$R_L=1993\\,\\Omega$），开环空载/带载增益为 $99.412 / 51.066$，闭环空载/带载增益为 $9.204 / 8.575$。"
            "输入归一化算得的开环 $R_o$、闭环 $R_{of}$ 及降幅分别约为多少？"
        ),
        "options": [
            {"key": "A", "text": "$R_o\\approx 1886.8\\,\\Omega$，$R_{of}\\approx 146.1\\,\\Omega$，输出电阻降低约 $92.25\\%$"},
            {"key": "B", "text": "$R_o\\approx 146.1\\,\\Omega$，$R_{of}\\approx 1886.8\\,\\Omega$，输出电阻增大 $12$ 倍"},
            {"key": "C", "text": "$R_o\\approx 2000\\,\\Omega$，$R_{of}\\approx 1000\\,\\Omega$，输出电阻降低 $50\\%$"},
            {"key": "D", "text": "$R_o\\approx 1886.8\\,\\Omega$，$R_{of}\\approx 1886.8\\,\\Omega$，负反馈不改变输出电阻"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "开环 $R_o=1993\\times(99.412/51.066-1)=1886.8\\,\\Omega$；闭环 $R_{of}=1993\\times(9.204/8.575-1)=146.1\\,\\Omega$，降幅 $(1886.8-146.1)/1886.8=92.25\\%$，与仿真降幅 $91.93\\%$ 高度一致。"
        ),
        "pptPage": 2,
    },
]
