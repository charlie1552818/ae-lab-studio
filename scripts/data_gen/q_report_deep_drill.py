"""Additional deep report-writing decomposition questions across Labs 1-5:
Breaks every report table, schematic wiring, oscilloscope reading, calculation step,
and hardware-vs-simulation verification into standalone interactive questions.
"""

DEEP_REPORT_QUESTIONS = [
    # ==================== Lab 1 Deep Report Decomposition ====================
    {
        "id": "L1-D01",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §4.2 · 2×2 工况仿真读数",
        "searchKeyword": "2x2工况 接入CE 带载 空载 仿真 Au",
        "stemMarkdown": (
            "在实验 1 的 Multisim $2\\times 2$ 动态工况仿真（输入 $79.88\\,\\mathrm{mV_{pp}}/1\\,\\mathrm{kHz}$）中，"
            "将「接入 $C_E$ 空载」「接入 $C_E$ 带载 $2.4\\,\\mathrm{k}\\Omega$」「断开 $C_E$ 空载」「断开 $C_E$ 带载 $2.4\\,\\mathrm{k}\\Omega$」"
            "四组电压放大倍数 $|A_u|$ 依次排列，完全对应的是哪一组？\n\n"
            "![实验1 接入CE空载仿真波形](materials/sim-figures/lab1/Lab1_01_CE_On_NoLoad_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "$20.314$、$10.183$、$2.137$、$1.069$"},
            {"key": "B", "text": "$10.183$、$20.314$、$1.069$、$2.137$"},
            {"key": "C", "text": "$20.314$、$20.314$、$2.137$、$2.137$"},
            {"key": "D", "text": "$105.17$、$50.01$、$10.18$、$5.09$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "接入 $R_L=R_c=2.4\\,\\mathrm{k}\\Omega$ 使交流负载减半，故接/断 $C_E$ 下带载增益均严格约为空载一半（$20.314\\to 10.183$、$2.137\\to 1.069$）；断开 $C_E$ 使未旁路射极电阻增至 $1.1\\,\\mathrm{k}\\Omega$，增益骤降约 $9.5$ 倍。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L1-D02",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §4.1 · 静态工作点节点电位",
        "searchKeyword": "静态仿真 UBQ UCQ UEQ E2节点 1.576V",
        "stemMarkdown": (
            "实验 1 Multisim 静态工作点仿真测得 $U_{BQ}=2.372\\,\\mathrm{V}$、$U_{CQ}=8.235\\,\\mathrm{V}$、$U_{EQ}=1.734\\,\\mathrm{V}$。"
            "问：在未旁路电阻 $R_{e1}=100\\,\\Omega$ 与旁路电阻 $R_{e2}=1\\,\\mathrm{k}\\Omega$ 连接点 $E_2$ 处的静态直流电位约为多少？"
        ),
        "options": [
            {"key": "A", "text": "约 $1.576\\,\\mathrm{V}$（$I_{EQ}\\cdot R_{e2}=1.576\\,\\mathrm{mA}\\times 1\\,\\mathrm{k}\\Omega$）"},
            {"key": "B", "text": "$0.000\\,\\mathrm{V}$（因旁路电容 $C_E$ 把 $E_2$ 对直流短路接地）"},
            {"key": "C", "text": "$1.734\\,\\mathrm{V}$（与发射极 E 电位完全相等）"},
            {"key": "D", "text": "$6.501\\,\\mathrm{V}$（等于 $U_{CEQ}$）"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$C_E$ 仅对交流短路、对直流开路，故直流通路中 $I_{EQ}=1.576\\,\\mathrm{mA}$ 依次流过 $R_{e1}=100\\,\\Omega$（压降 $0.158\\,\\mathrm{V}$）与 $R_{e2}=1\\,\\mathrm{k}\\Omega$（压降 $1.576\\,\\mathrm{V}$），因此 $U_{E2}=1.576\\,\\mathrm{V}$。"
        ),
        "pptPage": 8,
    },
    {
        "id": "L1-D03",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §4.3 · 断开 CE 后 Ri 与 Ro 仿真值",
        "searchKeyword": "断开CE Ri 9.189kΩ Ro 2.398kΩ 变化幅度",
        "stemMarkdown": (
            "在实验 1 Multisim 仿真中，将旁路电容 $C_E$ 从接入改为断开后，输入电阻 $R_i$ 与输出电阻 $R_o$ 各自的变化幅度为？"
        ),
        "options": [
            {"key": "A", "text": "$R_i$ 由 $6.943\\,\\mathrm{k}\\Omega$ 增至 $9.189\\,\\mathrm{k}\\Omega$（$+32.3\\%$），$R_o$ 由 $2.388\\,\\mathrm{k}\\Omega$ 微增至 $2.398\\,\\mathrm{k}\\Omega$（$+0.4\\%$）"},
            {"key": "B", "text": "$R_i$ 减小 $32.3\\%$，$R_o$ 增大 $90\\%$"},
            {"key": "C", "text": "$R_i$ 增至 $246.95\\,\\mathrm{k}\\Omega$，$R_o$ 降至 $0.24\\,\\mathrm{k}\\Omega$"},
            {"key": "D", "text": "$R_i$ 与 $R_o$ 均完全保持小数点后三位不变"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "断开 $C_E$ 虽然将基极看入阻抗升至 $246.95\\,\\mathrm{k}\\Omega$，但受偏置电阻 $R_b=9.56\\,\\mathrm{k}\\Omega$ 并联钳制，总 $R_i$ 增至 $9.189\\,\\mathrm{k}\\Omega$；而 $R_o=R_c\\parallel R_{o,\\mathrm{BJT}}$ 由 $R_c=2.4\\,\\mathrm{k}\\Omega$ 主导，仅微增 $+0.4\\%$。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-D04",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §3.1 · 静态与耦合电容容抗",
        "searchKeyword": "耦合电容 10uF 1kHz 15.9Ω",
        "stemMarkdown": (
            "实验 1 的输入与输出耦合电容均为 $C_1=C_2=10\\,\\mu\\mathrm{F}$。在测试频率 $f=1\\,\\mathrm{kHz}$ 下，它们的容抗 $X_C$ 约为多少？"
        ),
        "options": [
            {"key": "A", "text": "约 $15.9\\,\\Omega$，远小于千欧级输入/输出电阻，可视作中频交流通路短路"},
            {"key": "B", "text": "约 $1.59\\,\\mathrm{k}\\Omega$，会衰减掉一半输入信号"},
            {"key": "C", "text": "约 $159\\,\\mathrm{k}\\Omega$，相当于交流开路"},
            {"key": "D", "text": "约 $0.159\\,\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$X_C=\\dfrac{1}{2\\pi\\times 10^3\\times 10\\times 10^{-6}}\\approx 15.9\\,\\Omega$，相比 $R_i\\approx 6\\,\\mathrm{k}\\Omega$ 与 $R_L=2.4\\,\\mathrm{k}\\Omega$ 可忽略不计。"
        ),
        "pptPage": 8,
    },
    {
        "id": "L1-D05",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.2 · 硬件相位关系",
        "searchKeyword": "共射单管 反相 180度 示波器波形",
        "stemMarkdown": (
            "实验 1 硬件现场示波器实拍图中（CH1 测板端输入 $u_i$，CH2 测集电极耦合后输出 $u_o$），"
            "在 $1\\,\\mathrm{kHz}$ 中频不失真放大状态下，CH1 与 CH2 波形的相位关系是？测输入电阻 $R_i$ 时（CH1 测 $u_s$、CH2 测 $u_i$）两者相位关系又是？"
        ),
        "options": [
            {"key": "A", "text": "测 $A_u$ 时输出与输入反相 $180^\\circ$；测 $R_i$ 时 $u_s$ 与 $u_i$ 经纯阻性分压同相 $0^\\circ$"},
            {"key": "B", "text": "测 $A_u$ 与测 $R_i$ 时两通道均严格同相 $0^\\circ$"},
            {"key": "C", "text": "测 $A_u$ 时同相 $0^\\circ$；测 $R_i$ 时反相 $180^\\circ$"},
            {"key": "D", "text": "测 $A_u$ 时滞后 $90^\\circ$；测 $R_i$ 时超前 $90^\\circ$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "共射放大级输出电压与基极输入电压反相 $180^\\circ$，增益记负号；而串联电阻法测 $R_i$ 时 $R_s$ 与中频纯阻性 $R_i$ 构成分压器，因此 $u_s$ 与 $u_i$ 同相 $0^\\circ$。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L1-D06",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §7 · 饱和失真电阻调整方向",
        "searchKeyword": "饱和失真 Rb1 减小 22kΩ 增大 160kΩ",
        "stemMarkdown": (
            "若在实验 1 电路中观测到输出波形出现**底部削平（饱和失真）**，为消除失真使 $Q$ 点回到放大区中点，对上偏置电阻 $R_{b1}$ 应作何调整？"
        ),
        "options": [
            {"key": "A", "text": "适当增大 $R_{b1}$（压低 $U_{BQ}$ 与 $I_{CQ}$、提高 $U_{CEQ}$）"},
            {"key": "B", "text": "进一步减小 $R_{b1}$（继续抬高 $I_{CQ}$）"},
            {"key": "C", "text": "增大输入信号峰峰值至 $300\\,\\mathrm{mV_{pp}}$"},
            {"key": "D", "text": "把电源电压 $V_{CC}$ 降到 $5\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "共射电路底部削平意味着 $Q$ 点过高导致管子在输入正半周进入饱和；增大 $R_{b1}$ 可降低基极分压电位与静态电流，拉大 $U_{CEQ}$ 退出饱和区。"
        ),
        "pptPage": 7,
    },

    # ==================== Lab 2 Deep Report Decomposition ====================
    {
        "id": "L2-D01",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §3.1 · 两级电阻配置核对",
        "searchKeyword": "实验2 参数 Rb1 100k Rb2 24k Rc1 2.2k Re1 200 Rc2 2k Re2 130",
        "stemMarkdown": (
            "实验 2 两级阻容耦合放大板中，第一级与第二级的直流通路总发射极电阻（$R_{e1}+R'_{e1}$ 与 $R_{e2}+R'_{e2}$）分别是多少？"
        ),
        "options": [
            {"key": "A", "text": "第一级 $0.2+1.6=1.8\\,\\mathrm{k}\\Omega$，第二级 $0.13+1.0=1.13\\,\\mathrm{k}\\Omega$"},
            {"key": "B", "text": "第一级 $1.1\\,\\mathrm{k}\\Omega$，第二级 $1.1\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "第一级 $200\\,\\Omega$，第二级 $130\\,\\Omega$"},
            {"key": "D", "text": "第一级 $2.2\\,\\mathrm{k}\\Omega$，第二级 $2.0\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "直流下旁路电容 $C_{e1},C_{e2}$ 开路，总直流射极电阻分别为 $1.8\\,\\mathrm{k}\\Omega$ 与 $1.13\\,\\mathrm{k}\\Omega$，由实测 $U_{EQ1}=1.64\\,\\mathrm{V}, U_{EQ2}=2.21\\,\\mathrm{V}$ 立即算得 $I_{EQ1}=0.911\\,\\mathrm{mA}$、$I_{EQ2}=1.956\\,\\mathrm{mA}$。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L2-D02",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §5.1 · 双级静态电位与放大区判别",
        "searchKeyword": "实验2 静态实测 T1 8.41V T2 5.89V",
        "stemMarkdown": (
            "实验 2 在校准电源 $V_{CC}=12.02\\,\\mathrm{V}$ 下实测 $T_1$ 为 $U_{B1}=2.25\\,\\mathrm{V}, U_{C1}=10.05\\,\\mathrm{V}, U_{E1}=1.64\\,\\mathrm{V}$；"
            "$T_2$ 为 $U_{B2}=2.84\\,\\mathrm{V}, U_{C2}=8.10\\,\\mathrm{V}, U_{E2}=2.21\\,\\mathrm{V}$。据此求得的两管 $U_{CEQ}$ 分别为？"
        ),
        "options": [
            {"key": "A", "text": "$U_{CEQ1}=8.41\\,\\mathrm{V}$，$U_{CEQ2}=5.89\\,\\mathrm{V}$，两级均处于正常放大区"},
            {"key": "B", "text": "$U_{CEQ1}=7.80\\,\\mathrm{V}$，$U_{CEQ2}=5.26\\,\\mathrm{V}$"},
            {"key": "C", "text": "$U_{CEQ1}=0.61\\,\\mathrm{V}$，$U_{CEQ2}=0.63\\,\\mathrm{V}$，两管均已饱和"},
            {"key": "D", "text": "$U_{CEQ1}=10.05\\,\\mathrm{V}$，$U_{CEQ2}=8.10\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$U_{CEQ1}=10.05-1.64=8.41\\,\\mathrm{V}$，$U_{CEQ2}=8.10-2.21=5.89\\,\\mathrm{V}\\approx V_{CC}/2$，且 $U_{BEQ1}=0.61\\,\\mathrm{V}, U_{BEQ2}=0.63\\,\\mathrm{V}$，完全吻合前级低流高阻、末级中点大摆幅的设计意图。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L2-D03",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §4 · 2.0kΩ 教材对照 vs 1.8kΩ 实接负载",
        "searchKeyword": "2.0kΩ 1.8kΩ 对照仿真 52.777 50.008",
        "stemMarkdown": (
            "在实验 2 Multisim 仿真中，带载 $1.8\\,\\mathrm{k}\\Omega$ 时总增益 $A_u=+50.008$，而改用教材标注负载 $2.0\\,\\mathrm{k}\\Omega$ 时总增益升至 $+52.777$。"
            "两者均与理论吻合的原因是？"
        ),
        "options": [
            {"key": "A", "text": "末级交流负载 $R'_{L2}=R_{c2}\\parallel R_L$ 由 $0.947\\,\\mathrm{k}\\Omega$ 增至 $1.000\\,\\mathrm{k}\\Omega$（增大 $5.56\\%$），而第一级增益 $-7.641$ 丝毫不变，故总增益同比例提高约 $5.54\\%$"},
            {"key": "B", "text": "换用 $2.0\\,\\mathrm{k}\\Omega$ 负载改变了第二级静态电流 $I_{CQ2}$"},
            {"key": "C", "text": "换用 $2.0\\,\\mathrm{k}\\Omega$ 负载使第一级增益翻倍"},
            {"key": "D", "text": "属于仿真软件随机数值误差"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$2.0\\parallel 2.0=1.000\\,\\mathrm{k}\\Omega$ 比 $2.0\\parallel 1.8=0.9474\\,\\mathrm{k}\\Omega$ 恰好大 $5.55\\%$，仿真总增益 $52.777/50.008=1.0554$，精确验证末级负载分流模型。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L2-D04",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §3.1 · 输入偏置要求",
        "searchKeyword": "25mVpp 0V直流偏置 对称零线",
        "stemMarkdown": (
            "实验 2 用 AFG1022 输入 $1\\,\\mathrm{kHz}$、$25\\,\\mathrm{mV_{pp}}$ 正弦信号时，为什么课堂要求直流偏置必须设为 $0\\,\\mathrm{V}$（对称于零线 $-12.5\\,\\mathrm{mV}\\sim +12.5\\,\\mathrm{mV}$）？"
        ),
        "options": [
            {"key": "A", "text": "避免在信号源输出叠入不必要直流偏移，保证示波器通道触发居中与峰峰值读数准确，且以示波器实测板端峰峰值（约 $25.6\\,\\mathrm{mV_{pp}}$）为准"},
            {"key": "B", "text": "因为输入端没有耦合电容，任何直流偏置都会直接烧毁第一级晶体管"},
            {"key": "C", "text": "只有 $0\\,\\mathrm{V}$ 偏置时频率才能达到 $1\\,\\mathrm{kHz}$"},
            {"key": "D", "text": "为了让输出总波形变成单向正电压"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "尽管输入端有 $C_1=10\\,\\mu\\mathrm{F}$ 隔直，设定 $0\\,\\mathrm{V}$ 偏置可保持源端波形对称于零线、防止上电充放电冲击与量程偏置，并以示波器实测值代入增益计算。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L2-D05",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §7 · 1.5 倍改进为何不能选固定电阻直连地",
        "searchKeyword": "E1直接接电阻到地 不用Cg 破坏Q点",
        "stemMarkdown": (
            "在实验 2 的 $1.5$ 倍增益板端改进中，如果省去隔直电容 $C_g=100\\,\\mu\\mathrm{F}$，直接把 $R_g=316\\,\\Omega$ 跨接在 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 之间，会发生什么错误？"
        ),
        "options": [
            {"key": "A", "text": "$R_g$ 直接与第一级直流射极电阻 $1.8\\,\\mathrm{k}\\Omega$ 并联，使直流射极电阻剧降至 $269\\,\\Omega$，大幅抬高 $I_{EQ1}$ 彻底破坏 $Q_1$ 甚至令 $T_1$ 饱和，违反「不动 Q 点」硬性要求"},
            {"key": "B", "text": "静态工作点完全不变，只是交流增益下降一半"},
            {"key": "C", "text": "会让第二级 $T_2$ 立刻截止"},
            {"key": "D", "text": "没有任何影响，电容 $C_g$ 是多余元件"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "必须串入大容量隔直电容 $C_g=100\\,\\mu\\mathrm{F}$ 实现直流开路、交流短路，才能在保持 $Q_1$ 五位小数完全不变的前提下精确降低交流发射极电阻。"
        ),
        "pptPage": 4,
    },

    # ==================== Lab 3 Deep Report Decomposition ====================
    {
        "id": "L3-D01",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §1.1 · 双端输出极性约定",
        "searchKeyword": "双端输出 Uod UC1-UC2 红表笔 黑表笔 极性",
        "stemMarkdown": (
            "实验 3 测量双端输出差模电压 $U_{od}=U_{C1}-U_{C2}$ 时，若万用表红表笔接 $C_1$、黑表笔接 $C_2$，输入双端差模 $(u_{i1}=+0.1\\,\\mathrm{V}, u_{i2}=-0.1\\,\\mathrm{V})$，"
            "则 $U_{C1}$、$U_{C2}$ 与 $U_{od}$ 的变化方向及读数符号为？"
        ),
        "options": [
            {"key": "A", "text": "$U_{C1}$ 下降至约 $2.95\\,\\mathrm{V}$，$U_{C2}$ 上升至约 $9.52\\,\\mathrm{V}$，故 $U_{od}=U_{C1}-U_{C2}\\approx -6.56\\,\\mathrm{V}$（负值）"},
            {"key": "B", "text": "$U_{C1}$ 上升至 $9.52\\,\\mathrm{V}$，$U_{C2}$ 下降至 $2.95\\,\\mathrm{V}$，$U_{od}\\approx +6.56\\,\\mathrm{V}$"},
            {"key": "C", "text": "$U_{C1}$ 与 $U_{C2}$ 同步上升至 $9.52\\,\\mathrm{V}$，$U_{od}=0\\,\\mathrm{V}$"},
            {"key": "D", "text": "$U_{C1}$ 与 $U_{C2}$ 均下降至 $2.95\\,\\mathrm{V}$，$U_{od}=-5.90\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "左右两侧各自为共射反相放大：$u_{i1}>0$ 使 $V_1$ 电流增大、$U_{C1}$ 下降；$u_{i2}<0$ 使 $V_2$ 电流减小、$U_{C2}$ 上升，因此 $U_{od}=U_{C1}-U_{C2}=-6.56\\,\\mathrm{V}$，$A_{d,\\text{双}}=-6.56/0.2=-32.8$。"
        ),
        "pptPage": 10,
    },
    {
        "id": "L3-D02",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §1.1 · 两种尾部互斥接线",
        "searchKeyword": "尾部开路 截止 互斥二选一 Re1 V3",
        "stemMarkdown": (
            "在实验 3 差动电路板上，公共射极底部配有 $R_{e1}=10\\,\\mathrm{k}\\Omega$ 与 $V_3$ 恒流源两个支路插口。若忘记接通其中任一支路（公共射极悬空开路），会出现什么现象？"
        ),
        "options": [
            {"key": "A", "text": "$V_1$ 与 $V_2$ 均无直流发射极通路而全部截止，两管集电极电位均升至约 $+12\\,\\mathrm{V}$"},
            {"key": "B", "text": "两管进入深度饱和，$U_{C1}=U_{C2}\\approx 0\\,\\mathrm{V}$"},
            {"key": "C", "text": "差模放大倍数翻倍、共模抑制比趋于无穷大"},
            {"key": "D", "text": "电路自动退化为普通共射单管放大器"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "公共射极必须互斥接通 $R_{e1}$ 或 $V_3$ 二选一才能提供约 $1.15\\,\\mathrm{mA}$ 的直流尾电流；开路则无电流两管截止，同时接通则会使两尾并联电流加倍偏离设计工作点。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L3-D03",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §4.1 · V3 恒流源直流偏置估算",
        "searchKeyword": "V3 恒流源 R1 62k R2 13k Re2 3k 尾电流 1.16mA",
        "stemMarkdown": (
            "实验 3 恒流源尾管 $V_3$ 接在 $-12\\,\\mathrm{V}$ 电源与地之间，偏置电阻 $R_1=62\\,\\mathrm{k}\\Omega$（接地）、$R_2=13\\,\\mathrm{k}\\Omega$（接 $-12\\,\\mathrm{V}$），射极电阻 $R_{e2}=3\\,\\mathrm{k}\\Omega$ 接 $-12\\,\\mathrm{V}$。"
            "请问 $V_3$ 基极对地电位 $U_{B3}$ 与恒流尾电流 $I_{E3}$ 分别约为多少？"
        ),
        "options": [
            {"key": "A", "text": "$U_{B3}\\approx -7.9\\,\\mathrm{V}$（实测 $-7.90\\,\\mathrm{V}$），$U_{E3}\\approx -8.5\\,\\mathrm{V}$，$I_{E3}\\approx 1.16\\,\\mathrm{mA}$（每管分流约 $0.58\\,\\mathrm{mA}$）"},
            {"key": "B", "text": "$U_{B3}\\approx +7.9\\,\\mathrm{V}$，$I_{E3}\\approx 4.0\\,\\mathrm{mA}$"},
            {"key": "C", "text": "$U_{B3}\\approx -2.08\\,\\mathrm{V}$，$I_{E3}\\approx 3.3\\,\\mathrm{mA}$"},
            {"key": "D", "text": "$U_{B3}\\approx -11.4\\,\\mathrm{V}$，$I_{E3}\\approx 0.1\\,\\mathrm{mA}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "注意 $R_1=62\\,\\mathrm{k}\\Omega$ 接 $0\\,\\mathrm{V}$、$R_2=13\\,\\mathrm{k}\\Omega$ 接 $-12\\,\\mathrm{V}$ 跨接 $12\\,\\mathrm{V}$（或按实测 $-7.90\\,\\mathrm{V}$ 分压，$U_{B3}$ 位于 $-12\\,\\mathrm{V}$ 上方约 $4.1\\,\\mathrm{V}$ 即 $-7.9\\,\\mathrm{V}$），减去 $U_{BE3}\\approx 0.6\\,\\mathrm{V}$ 得 $U_{E3}=-8.50\\,\\mathrm{V}$，故 $R_{e2}=3\\,\\mathrm{k}\\Omega$ 两端压降 $3.50\\,\\mathrm{V}$，$I_{E3}=3.50/3\\approx 1.17\\,\\mathrm{mA}$。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L3-D04",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §4.2 · 1% 失配下两尾共模抗干扰对比",
        "searchKeyword": "1%失配 Re1 共模漂移 0.966mV V3 1uV",
        "stemMarkdown": (
            "当 $R_{c1}$ 存在 $+1\\%$ 失配（$10.1\\,\\mathrm{k}\\Omega$ 对 $10.0\\,\\mathrm{k}\\Omega$）并施加 $\\pm 0.1\\,\\mathrm{V}$ 共模输入时，"
            "Multisim 仿真显示 $R_{e1}$ 尾双端输出产生 $0.966\\,\\mathrm{mV}$ 共模漂移（$\\mathrm{CMRR}=6775 / 76.62\\,\\mathrm{dB}$），而 $V_3$ 恒流源尾双端共模漂移仅约 $1\\,\\mu\\mathrm{V}$。"
            "这一结果说明？"
        ),
        "options": [
            {"key": "A", "text": "即使存在实际器件失配，恒流源尾依然能把共模信号先在单端大幅扼杀，从而使双端实际 CMRR 远超公共尾电阻方案"},
            {"key": "B", "text": "只要采用双端输出，不管用 $R_{e1}$ 还是 $V_3$ 尾部，实际电路的 CMRR 都永远是无穷大"},
            {"key": "C", "text": "器件失配 $1\\%$ 会使 $V_3$ 恒流源的共模漂移大于 $R_{e1}$ 尾"},
            {"key": "D", "text": "电阻失配只影响交流放大倍数，不影响直流输出"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "理想完全对称下双端共模严格抵消为零；但真实电路必有失配，只有靠高动态内阻恒流源尾先压低单端共模增益，才能在失配条件下依然维持超高双端 CMRR。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L3-D05",
        "chapterId": "lab3",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验3 报告 §5.2 · 扣除基线计算直流差模增益",
        "searchKeyword": "扣除零输入基线 Ad双 差模增益计算",
        "stemMarkdown": (
            "在实验 3 硬件测量中，$V_3$ 尾零输入调零残压 $U_{od}(0)=-4.6\\,\\mathrm{mV}$，施加 $(+0.1,-0.1)\\,\\mathrm{V}$ 后测得 $U_{od}=-6.56\\,\\mathrm{V}$。"
            "按规范扣除各自尾部零输入基线公式 $A_{d,\\text{双}}=\\dfrac{U_{od}-U_{od}(0)}{U_{i1}-U_{i2}}$ 计算，结果应为？"
        ),
        "options": [
            {"key": "A", "text": "$-32.78$"},
            {"key": "B", "text": "$-65.55$"},
            {"key": "C", "text": "$-16.39$"},
            {"key": "D", "text": "$+32.78$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$U_{id}=0.1-(-0.1)=0.2\\,\\mathrm{V}$，扣除基线后 $\\Delta U_{od}=-6.56-(-0.0046)=-6.5554\\,\\mathrm{V}$，故 $A_{d,\\text{双}}=-6.5554/0.2=-32.78$。"
        ),
        "pptPage": 10,
    },

    # ==================== Lab 4 Deep Report Decomposition ====================
    {
        "id": "L4-D01",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §1.1 · Rf 参数版本核对",
        "searchKeyword": "Rf 2kΩ 10kΩ 实验板 反馈系数 0.09091",
        "stemMarkdown": (
            "实验 4 跨级交流电压串联负反馈支路中，实际实验板与报告册中反馈电阻 $R_f$ 的阻值（区别于旧版教程印错的 $10\\,\\mathrm{k}\\Omega$）以及对应反馈系数 $F_{uu}\\approx R_{e1}/(R_f+R_{e1})$ 分别是？"
        ),
        "options": [
            {"key": "A", "text": "$R_f=2\\,\\mathrm{k}\\Omega$，$F_{uu}=200/(2000+200)=0.09091$（深度负反馈粗估 $1/F_{uu}=11.0$）"},
            {"key": "B", "text": "$R_f=10\\,\\mathrm{k}\\Omega$，$F_{uu}=200/10200=0.0196$（粗估 $51.0$）"},
            {"key": "C", "text": "$R_f=200\\,\\Omega$，$F_{uu}=0.500$（粗估 $2.0$）"},
            {"key": "D", "text": "$R_f=20\\,\\mathrm{k}\\Omega$，$F_{uu}=0.0099$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "硬件板载 $R_f=2\\,\\mathrm{k}\\Omega, R_{e1}=200\\,\\Omega$，由此实测闭环空载增益 $9.204$、仿真 $9.308$，计入 $2.2\\,\\mathrm{k}\\Omega$ 反馈网络负载效应后理论值 $9.124$ 与实测仅差 $-0.87\\%$。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L4-D02",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §5.2 · 硬件四工况带载保持率对比",
        "searchKeyword": "开环保持率 51.37% 闭环保持率 93.17% 带载能力",
        "stemMarkdown": (
            "实验 4 接入实测负载 $R_L=1993\\,\\Omega$ 后，硬件测得开环增益由 $99.412$ 降至 $51.066$，闭环增益由 $9.204$ 降至 $8.575$。"
            "开环与闭环的带载输出保持率（$|A_{u,\\mathrm{L}}|/|A_{u,\\mathrm{NL}}|$）分别约为多少？"
        ),
        "options": [
            {"key": "A", "text": "开环仅 $51.37\\%$，闭环跃升至 $93.17\\%$（仿真为 $50.09\\%$ 对 $92.56\\%$）"},
            {"key": "B", "text": "开环 $93.17\\%$，闭环降至 $51.37\\%$"},
            {"key": "C", "text": "开环与闭环均为 $50.0\\%$"},
            {"key": "D", "text": "开环 $10.0\\%$，闭环 $50.0\\%$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "电压串联负反馈将输出电阻由 $1886.8\\,\\Omega$ 压低至 $146.1\\,\\Omega$，使输出端口接近理想恒压源，接入约 $2\\,\\mathrm{k}\\Omega$ 重负载时幅值仍保持 $93.17\\%$。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L4-D03",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §8.3 · 电流串联变载与输出电阻提升",
        "searchKeyword": "电流串联 RL 1k 2k 3k 跨导 1.15% Rof 171.1kΩ 86倍",
        "stemMarkdown": (
            "在实验 4 拓展题修正后的电流串联负反馈电路中，将浮地负载 $R_L$ 从 $1\\,\\mathrm{k}\\Omega$ 增大到 $3\\,\\mathrm{k}\\Omega$（变化 $3$ 倍），"
            "仿真测得输出电压 $U_{L,\\mathrm{pp}}$ 同步从 $20.311\\,\\mathrm{mV}$ 线性增至 $60.233\\,\\mathrm{mV}$，输出跨导 $G_m=i_L/u_i$ 仅从 $1.0070\\,\\mathrm{mA/V}$ 降至 $0.9955\\,\\mathrm{mA/V}$（下降 $1.15\\%$）。"
            "由此诺顿等效反推的闭环输出电阻 $R_{of}$ 约为多少？"
        ),
        "options": [
            {"key": "A", "text": "约 $171.1\\,\\mathrm{k}\\Omega$，较开环输出电阻 $1.99\\,\\mathrm{k}\\Omega$ 提升约 $86$ 倍"},
            {"key": "B", "text": "约 $146.1\\,\\Omega$，较开环降低 $92\\%$"},
            {"key": "C", "text": "约 $2.00\\,\\mathrm{k}\\Omega$，与开环几乎相同"},
            {"key": "D", "text": "约 $970\\,\\Omega$，等于采样电阻 $R_{e1}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "电流负反馈大幅提高输出电阻使输出端呈优良受控恒流源特性：由诺顿分流公式 $\\dfrac{G_{m1}}{G_{m3}}=\\dfrac{R_{of}+R_{L3}}{R_{of}+R_{L1}}$ 解得 $R_{of}\\approx 171.1\\,\\mathrm{k}\\Omega$。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L4-D04",
        "chapterId": "lab4",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验4 报告 §4 · 静态工作点跨工况一致性",
        "searchKeyword": "开环 闭环 CSFB 静态工作点 不变 隔直电容",
        "stemMarkdown": (
            "在实验 4 中，从「开环空载」切换到「跨级电压串联闭环」，再改造成「拓展题电流串联负反馈（含 $C_{e2}$ 上移与 $R_{e1}/R'_{e1}$ 重配）」，"
            "两只 2N2222A 的直流静态工作点会如何变化？"
        ),
        "options": [
            {"key": "A", "text": "全部工况的直流静态工作点完全保持不变，因为跨级支路串有 $C_f=10\\,\\mu\\mathrm{F}$、输出串有 $C_3=10\\,\\mu\\mathrm{F}$，且 $R_{e1}+R'_{e1}=1.8\\,\\mathrm{k}\\Omega$ 直流总阻值守恒"},
            {"key": "B", "text": "闭合 $R_f$--$C_f$ 后第一级静态电流会增大 10 倍"},
            {"key": "C", "text": "把 $C_{e2}$ 上移至 $\\mathrm{E}_2$ 后第二级静态电流会暴跌一半"},
            {"key": "D", "text": "改为电流串联后两管都会进入饱和区"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "这是模拟电路交流/直流解耦设计的精髓：全部反馈与增益微调仅作用于交流通路，直流通路拓扑与总阻值丝毫不改，保证动态摆幅空间稳固。"
        ),
        "pptPage": 1,
    },

    # ==================== Lab 5 Deep Report Decomposition ====================
    {
        "id": "L5-D01",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §2 · UA741CD 核心电气参数",
        "searchKeyword": "UA741CD 压摆率 0.5V/us 饱和输出 ±10V 开环增益",
        "stemMarkdown": (
            "实验 5 选用的通用运放 `UA741CD` 在 $\\pm 12\\,\\mathrm{V}$ 供电下的典型关键参数（开环增益 $A_{od}$、单位增益带宽、压摆率 $\\mathrm{SR}$ 与最大不削顶输出范围 $\\pm U_{\\mathrm{om}}$）约为？"
        ),
        "options": [
            {"key": "A", "text": "$A_{od}\\approx 2\\times 10^5$、带宽约 $1\\,\\mathrm{MHz}$、$\\mathrm{SR}\\approx 0.5\\,\\mathrm{V/\\mu s}$、饱和输出约 $\\pm 10.0\\,\\mathrm{V}$"},
            {"key": "B", "text": "$A_{od}\\approx 100$、带宽 $10\\,\\mathrm{kHz}$、$\\mathrm{SR}\\approx 50\\,\\mathrm{V/\\mu s}$、轨到轨输出 $\\pm 12.0\\,\\mathrm{V}$"},
            {"key": "C", "text": "$A_{od}\\approx 2\\times 10^5$、$\\mathrm{SR}\\approx 0.5\\,\\mathrm{V/\\mu s}$、输出可直接达到 $\\pm 12.0\\,\\mathrm{V}$ 无压降"},
            {"key": "D", "text": "$A_{od}\\approx 10$、开环输出电阻 $10\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "`UA741CD` 为经典双极型通用运放，非轨到轨输出，在 $\\pm 12\\,\\mathrm{V}$ 供电下距电源轨有约 $1.5\\sim 2.0\\,\\mathrm{V}$ 死区，正饱和上限恰约 $+10.0\\,\\mathrm{V}$；且 $0.5\\,\\mathrm{V/\\mu s}$ 的有限压摆率正是整机级联微调 $R_8$ 的直接原因。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L5-D02",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.1 · 第一级平衡电阻与同相相位",
        "searchKeyword": "U1 同相过零比较 R1 10k R2 10k 同相方波",
        "stemMarkdown": (
            "实验 5 第一级 `U1` 需将输入 $\\pm 3\\,\\mathrm{V}$ 正弦波变换为与输入**同相**的 $\\pm 6\\,\\mathrm{V}$ 双向方波 `UO1`。"
            "因此输入正弦波 `IN` 应经 $R_1=10\\,\\mathrm{k}\\Omega$ 接入 `U1` 的哪一端？反相端如何处理？\n\n"
            "![实验5 第一级原理图](materials/sim-figures/lab5/Lab5_01_Stage1_Comparator_sch.png)"
        ),
        "options": [
            {"key": "A", "text": "`IN` 经 $R_1=10\\,\\mathrm{k}\\Omega$ 接同相端（$+$），反相端（$-$）经匹配平衡电阻 $R_2=10\\,\\mathrm{k}\\Omega$ 接地，构成同相过零比较器"},
            {"key": "B", "text": "`IN` 接反相端（$-$），同相端（$+$）直接接 $+12\\,\\mathrm{V}$"},
            {"key": "C", "text": "`IN` 接反相端（$-$），输出经 $10\\,\\mathrm{k}\\Omega$ 反馈至反相端构成反相比例放大器"},
            {"key": "D", "text": "同相端与反相端短接在一起同时接 `IN`"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "输入接同相端、反相端经平衡电阻 $R_2$ 参考地构成同相过零比较器：$u_i>0$ 时输出正饱和并被稳压管限幅至 $+6\\,\\mathrm{V}$，$u_i<0$ 时限幅至 $-6\\,\\mathrm{V}$，严格与 `IN` 同相。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L5-D03",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.3 · 平衡电阻选取原则",
        "searchKeyword": "平衡电阻 R9 4.7kΩ R14 4.7kΩ 偏置电流",
        "stemMarkdown": (
            "在实验 5 反相积分级 `U3`（$R_8\\approx 5\\,\\mathrm{k}\\Omega, R_{10}=51\\,\\mathrm{k}\\Omega$）与反相加法级 `U4`（$R_{11}=10\\,\\mathrm{k}\\Omega, R_{12}=40\\,\\mathrm{k}\\Omega, R_{13}=10\\,\\mathrm{k}\\Omega$）中，"
            "同相端均接入了平衡电阻 $R_9=R_{14}=4.7\\,\\mathrm{k}\\Omega$ 接地。接入该电阻的目的是？"
        ),
        "options": [
            {"key": "A", "text": "使同相端与反相端对地直流等效电阻近似相等（$R_8\\parallel R_{10}\\approx 4.6\\,\\mathrm{k}\\Omega$，$R_{11}\\parallel R_{12}\\parallel R_{13}=4.44\\,\\mathrm{k}\\Omega$），最大限度抵消运放输入偏置电流引起的输出直流失调"},
            {"key": "B", "text": "增大该级的交流电压放大倍数"},
            {"key": "C", "text": "给运放同相端注入 $+4.7\\,\\mathrm{V}$ 偏置电压"},
            {"key": "D", "text": "防止输出三角波频率漂移"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "双极型输入级运放 `UA741CD` 存在数十至数百纳安的输入偏置电流，匹配同/反相端对地直流等效电阻可把两输入端产生的附加失调电压转化为共模予以抵消。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L5-D04",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §4 · 实验室板载硬件资源映射",
        "searchKeyword": "MK-3A ZYMNX-1 4片运放 串联20k 并联10k",
        "stemMarkdown": (
            "方案 C 需要 4 片 `UA741CD` 以及 $R_5=40\\,\\mathrm{k}\\Omega$、$R_7=5\\,\\mathrm{k}\\Omega$ 等电阻。在实验室 `MK-3A`（3 路运放座）与 `ZYMNX-1` 实验箱上的合理实现方式是？"
        ),
        "options": [
            {"key": "A", "text": "`MK-3A` 装 3 片 + `ZYMNX-1` 设计区装第 4 片共 4 片 `UA741CD`；$40\\,\\mathrm{k}\\Omega$ 用两只 $20\\,\\mathrm{k}\\Omega$ 串联，$5\\,\\mathrm{k}\\Omega$ 用两只 $10\\,\\mathrm{k}\\Omega$ 并联"},
            {"key": "B", "text": "强行把两片运放叠加插进同一个 8 脚插座"},
            {"key": "C", "text": "省略第四片运放 `U4`，直接用 `U3` 输出满足正半周上升和 $0\\sim +6\\,\\mathrm{V}$"},
            {"key": "D", "text": "只用单个 555 定时器替代全部运放"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "该硬件资源映射方案充分利用实验室现有 3+1 路 8 脚运放座与标准电阻串并联组合，完全满足 6 学时现场快速搭接需求。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L5-D05",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.3 · 三角波相位判别",
        "searchKeyword": "三角波 正半周上升 负半周下降 UO3 相位",
        "stemMarkdown": (
            "对照实验 5 课件第 6 页四通道参考截图，输出单向三角波 `UO3`（$0\\sim +6\\,\\mathrm{V}$）在原正弦输入 `IN` 正半周（$u_i>0$）与负半周（$u_i<0$）期间的正确斜率方向是？\n\n"
            "![实验5 完整级联UO2与UO3实时示波器波形](materials/sim-figures/lab5/Lab5_04_Full_Cascaded_UO2_UO3_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "在 `IN` 正半周由 $0\\,\\mathrm{V}$ 线性上升至 $+6\\,\\mathrm{V}$，在 `IN` 负半周由 $+6\\,\\mathrm{V}$ 线性下降至 $0\\,\\mathrm{V}$"},
            {"key": "B", "text": "在 `IN` 正半周由 $+6\\,\\mathrm{V}$ 线性下降至 $0\\,\\mathrm{V}$，在 `IN` 负半周上升"},
            {"key": "C", "text": "在 `IN` 过零点处出现阶跃跳变"},
            {"key": "D", "text": "频率为输入正弦波的两倍（$2\\,\\mathrm{kHz}$）"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "实测 `XSC1` 游标精确印证：在 `UO1/UO2` 正半周下降沿处 `UO3` 到达峰值 $+6.046\\,\\mathrm{V}$，在负半周上升沿处回到谷值 $+0.096\\,\\mathrm{V}$，相位、幅值与直流偏移全部达标。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L5-D06",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §6.2 · 未缓冲节点 UO1 带载改进",
        "searchKeyword": "UO1 接2kΩ 降0.13V 电压跟随器 阻抗隔离",
        "stemMarkdown": (
            "在实验 5 负载特性测试中，直接向未缓冲的双向稳压限幅节点 `UO1` 并联 $2\\,\\mathrm{k}\\Omega$ 负载，使 `UO1` 峰峰值下降 $0.13\\,\\mathrm{V}$。"
            "若工程中需要从 `UO1` 直接驱动低阻重负载而不拉低稳压幅值，最标准的电路改进是在 `UO1` 之后插入哪一级电路？"
        ),
        "options": [
            {"key": "A", "text": "一级运放电压跟随器（单位增益同相缓冲级），利用其极高输入电阻与极低输出电阻实现阻抗隔离"},
            {"key": "B", "text": "一只 $10\\,\\mathrm{k}\\Omega$ 串联限流电阻"},
            {"key": "C", "text": "一只 $10\\,\\mu\\mathrm{F}$ 隔直耦合电容"},
            {"key": "D", "text": "把 $R_3$ 从 $510\\,\\Omega$ 增大到 $3.3\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "电压跟随器不消耗稳压节点的电流，同时靠深度电压负反馈把输出电阻降到远小于 $1\\,\\Omega$，是未缓冲参考节点驱动重负载的标准工程解。"
        ),
        "pptPage": 7,
    },
]
