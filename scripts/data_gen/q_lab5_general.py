"""Lab 5 (Integrated Op-Amp Waveform Conversion) and General Instrumentation / Report-Writing questions.
Covers EVERY report section AND EVERY teacher-posed question (Slide 9 Q1 & Q2, load analysis, class notice, cross-lab skills).
"""

LAB5_QUESTIONS = [
    # ---------- Lab 5: Teacher / Slide Required Questions ----------
    {
        "id": "L5-T01",
        "chapterId": "lab5",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "实验5 课件思考题1",
        "sourceLabel": "实验5 课件第 9 页 · 思考题 1",
        "searchKeyword": "调整电源 限幅 饱和压降 共享电源轨 饱和恢复 共模范围",
        "relatedProblemId": "prob-lab5-qa",
        "stemMarkdown": (
            "**【实验 5 课件第 9 页思考题 1】** 在波形变换电路设计中，为何不推荐采用调整直流电源电压的方式来直接凑出 $\\pm 6\\,\\mathrm{V}$ 或 $0\\sim +10\\,\\mathrm{V}$ 方波输出？请从五个工程维度完整阐释。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **饱和压降离散且随负载和温度漂移**：`UA741CD` 输出级距电源轨存在 $1.5\\sim 2.0\\,\\mathrm{V}$ 饱和死区，不同批次芯片正负压降既不对称也不一致，且随负载电流和温升明显漂移，精度远低于稳压管基准。\n"
            "2. **破坏同板多级共享电源轨与参考电平**：`MK-3A` 运放板三路运放共用固定 $\\pm 12\\,\\mathrm{V}$ 电源总线；为迁就第一级 $\\pm 6\\,\\mathrm{V}$ 调低电源会压缩第二级摆幅，导致根本无法输出 $+10\\,\\mathrm{V}$，同时依托 $\\pm 12\\,\\mathrm{V}$ 的偏置电平全部失效。\n"
            "3. **加重深度饱和恢复延迟与波形失真**：靠电源轨硬削顶会使运放内部级间晶体管与补偿电容深度饱和，过零翻转延迟变长且正负不对称，进而放大后级积分器直流偏移。\n"
            "4. **压缩共模输入范围与动态指标**：改变或降低双电源对称性会缩小允许的输入共模范围；若改单电源且输入含 $-3\\,\\mathrm{V}$ 负半周，会超限造成倒相锁定甚至损坏输入级。\n"
            "5. **违背标准化工程电源设计原则**：工程供电轨通常固定为标准等级（$\\pm 12\\,\\mathrm{V}/\\pm 15\\,\\mathrm{V}/+5\\,\\mathrm{V}$），各级幅值与偏置须靠电路拓扑、稳压基准和比例电阻精确确立。"
        ),
        "pptPage": 9,
    },
    {
        "id": "L5-T02",
        "chapterId": "lab5",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "实验5 课件思考题2",
        "sourceLabel": "实验5 课件第 9 页 · 思考题 2",
        "searchKeyword": "直接电压源 抬高输出电位 硬短路 浮地共地冲突 串电阻高阻抗",
        "relatedProblemId": "prob-lab5-qa",
        "stemMarkdown": (
            "**【实验 5 课件第 9 页思考题 2】** 为何不能直接在运放输出端连接外部直流电压源将输出波形电位抬高（如抬高 $+5\\,\\mathrm{V}$ 或 $+3\\,\\mathrm{V}$）？"
            "请分别分析并联直流源、串联浮地直流源、串接电阻注入三种错误企图的后果，并给出规范电路实现方式。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **直接并联直流电压源会导致硬短路并烧毁芯片**：理想直流稳压源内阻极低，并联在运放输出端会把节点电位死钳在 $V_{\\mathrm{DC}}$，交流波形完全消失，运放输出级被迫向低阻电源灌拉极限短路电流，触发过流保护、发热甚至烧毁。\n"
            "2. **串联浮地直流电压源不具通用性且极易共地短接**：多路偏置（$+5\\,\\mathrm{V}$ 与 $+3\\,\\mathrm{V}$）需要多台彼此电气完全隔离的独立浮空电源，现实中不可行；且多通道示波器探头鳄鱼夹内部共地，一旦同时观测多路波形就会把浮地源两端直接经示波器地线短接。\n"
            "3. **通过电阻注入输出端会导致衰减或输出阻抗飙升**：在运放输出端与直流源间串阻，由于负反馈运放本身输出电阻 $\\ll 1\\,\\Omega$，直流源全降在串联电阻上抬不起电位；若在运放输出口再串电阻构成分压求和，又会大幅抬高输出阻抗，带载后幅值与偏置同时跌落。\n"
            "4. **规范实现方式**：利用集成运放构成同相或反相线性求和电路，把系统共地固定电源 $+12\\,\\mathrm{V}$ 或 $-12\\,\\mathrm{V}$ 经高精度电阻引入运放输入端完成安全共地的直流搬移，同时依靠深度电压负反馈维持 $R_{of}\\ll 1\\,\\Omega$ 的强带载能力。"
        ),
        "pptPage": 9,
    },
    {
        "id": "L5-T03",
        "chapterId": "lab5",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "ppt_end_hw",
        "teacherPickBadge": "课件第7页级间与带载分析",
        "sourceLabel": "实验5 课件第 7 页第 3 条 · 级间与带载定量分析",
        "searchKeyword": "级间负载 R3 510Ω 3.3kΩ UO1未缓冲 UO2 UO3 深度负反馈",
        "relatedProblemId": "prob-lab5-load",
        "stemMarkdown": (
            "**【课件第 7 页第 3 条必做要求】** 结合实验 5 整机 6 种工况仿真数据，定量分析：\n"
            "（1）为什么第一级限流电阻取 $R_3=510\\,\\Omega$ 时级联后 `UO1` 几乎不变，而误取 $R_3=3.3\\,\\mathrm{k}\\Omega$ 时会导致全链路崩溃？\n"
            "（2）为什么 `UO2`、`UO3` 接 $10\\,\\mathrm{k}\\Omega$ 直至 $1\\,\\mathrm{k}\\Omega$ 负载均稳定，而 `UO1` 接 $2\\,\\mathrm{k}\\Omega$ 负载峰峰值会跌落 $0.13\\,\\mathrm{V}$？\n\n"
            "![实验5 带2kΩ负载整机原理图](materials/sim-figures/lab5/Lab5_06_Full_Cascaded_LoadTest_sch.png)\n"
            "![实验5 带2kΩ负载实时示波器波形](materials/sim-figures/lab5/Lab5_06_Full_Cascaded_LoadTest_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **级间负载效应与 $R_3$ 临界条件**：`UO1` 是限流电阻 $R_3$ 与双向 `1N4733A` 组成的开环稳压节点。级联后，第三级反相虚地输入端（$R_8=4.8\\,\\mathrm{k}\\Omega$）向 `UO1` 抽取约 $\\pm 1.25\\,\\mathrm{mA}$，第二级同相求和网络在正负半周分别注入 $+0.10\\,\\mathrm{mA}/+0.30\\,\\mathrm{mA}$。\n"
            "   - 取 $R_3=510\\,\\Omega$ 时，`U1` 提供约 $7.8\\,\\mathrm{mA}$ 总电流，扣除后级负载后稳压管仍处深击穿低动态电阻区（$r_z\\approx 5\\sim 10\\,\\Omega$），级联前后 `UO1` 仅从 $\\pm 6.013\\,\\mathrm{V}$ 微变至 $\\pm 5.99\\,\\mathrm{V}$（$<0.4\\%$）。\n"
            "   - 误取 $R_3=3.3\\,\\mathrm{k}\\Omega$ 时，供电电流骤降至 $1.2\\,\\mathrm{mA}$，被第三级输入电流彻底抽干，稳压管退出稳压区，`UO1` 跌至不对称的 $-5.385\\sim +5.702\\,\\mathrm{V}$，进而拉坏 `UO2` 低电平（$+0.463\\,\\mathrm{V}$）并把 `UO3` 直流基线拉高超过 $2\\,\\mathrm{V}$（$+2.251\\sim +8.136\\,\\mathrm{V}$）。\n"
            "2. **节点带载能力差异**：`UO1` 不在负反馈环内，直接并接 $2\\,\\mathrm{k}\\Omega$ 额外抽走 $\\pm 3\\,\\mathrm{mA}$ 使稳压工作点下移，峰峰值降 $0.13\\,\\mathrm{V}$（如需重带载须在 `UO1` 后加电压跟随器隔离）；而 `UO2` 与 `UO3` 直接由处于深度电压负反馈的 `U2` 与 `U4` 输出，闭环输出电阻 $R_{of}=r_o/(1+A_{od}\\beta)\\ll 1\\,\\Omega$，在不超过运放最大输出电流（约 $20\\sim 25\\,\\mathrm{mA}$）下带 $10\\,\\mathrm{k}\\Omega$、$2\\,\\mathrm{k}\\Omega$、$1\\,\\mathrm{k}\\Omega$ 负载幅值均稳定。"
        ),
        "pptPage": 7,
    },
    {
        "id": "L5-T04",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课前群通知",
        "sourceLabel": "实验5 老师课前群通知 · 稳压管选型",
        "searchKeyword": "5.1V 6.2V 单稳管 反向串联 1N4733A ±6V",
        "stemMarkdown": (
            "**【老师课前群通知】** 老师告知实验室备有 $6.2\\,\\mathrm{V}$ 与 $5.1\\,\\mathrm{V}$ 两种单向稳压管。"
            "为在第一级反向串联获得 $\\pm 6.0\\,\\mathrm{V}$ 双向对称方波 `UO1`，应当选用哪一种？为什么？"
        ),
        "options": [
            {"key": "A", "text": "选用两只 $5.1\\,\\mathrm{V}$ 单稳管（`1N4733A`）反向串联；正负半周分别一管反击穿 $5.1\\,\\mathrm{V}$、一管正导通约 $0.7\\sim 0.9\\,\\mathrm{V}$，总限幅精准落在 $\\pm 6.0\\,\\mathrm{V}$"},
            {"key": "B", "text": "选用两只 $6.2\\,\\mathrm{V}$ 单稳管反向串联，因为 $6.2\\,\\mathrm{V}$ 最接近 $6.0\\,\\mathrm{V}$"},
            {"key": "C", "text": "选用一只 $5.1\\,\\mathrm{V}$ 与一只 $6.2\\,\\mathrm{V}$ 同向串联"},
            {"key": "D", "text": "单只 $5.1\\,\\mathrm{V}$ 稳压管直接接地即可得到对称 $\\pm 6.0\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "反向串联双向限幅电压为 $U_Z+U_F$：选 $5.1\\,\\mathrm{V}$ 管在约 $7.8\\,\\mathrm{mA}$ 电流下实测恰好为 $\\pm 6.013\\,\\mathrm{V}$；若误选 $6.2\\,\\mathrm{V}$ 管会叠加正向压降变成 $\\pm 6.9\\sim 7.0\\,\\mathrm{V}$，偏高约 $15\\%$。"
        ),
        "pptPage": 4,
    },

    # ---------- Lab 5: Report-Writing Decomposed Questions ----------
    {
        "id": "L5-R01",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §4 · 方案对比与选型",
        "searchKeyword": "方案C 方案B 单向方波UO2 直接积分 饱和",
        "relatedProblemId": "prob-lab5-arch",
        "stemMarkdown": (
            "在实验 5 系统方案对比中，为什么不能采用“串联方案 B”——把第二级生成的 $0\\sim +10\\,\\mathrm{V}$ 单向正方波 `UO2` 直接送入积分器去产生三角波 `UO3`？"
        ),
        "options": [
            {"key": "A", "text": "`UO2` 含有 $+5.0\\,\\mathrm{V}$ 巨大直流均值，送入积分器后会持续单向充电使输出迅速冲顶/触底饱和，必须由直流均值为 $0\\,\\mathrm{V}$ 的双向方波 `UO1` 驱动积分级"},
            {"key": "B", "text": "`UO2` 的频率变成了 $2\\,\\mathrm{kHz}$，无法积分出 $1\\,\\mathrm{kHz}$ 三角波"},
            {"key": "C", "text": "`UO2` 输出电阻太高，带不动积分电阻"},
            {"key": "D", "text": "积分器只能对正弦波积分，不能对方波积分"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "任何直流均值非零的信号经过积分器都会产生线性递增或递减的直流漂移并迅速打到电源轨饱和；因此方案 C 从直流均值为 $0\\,\\mathrm{V}$ 的 `UO1` 引出两路并行支路分别生成 `UO2` 与 `UO3`。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L5-R02",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.2 · 第二级同相求和参数推导",
        "searchKeyword": "同相求和 R4 20k R5 40k R6 20k R7 5k uo2",
        "stemMarkdown": (
            "实验 5 第二级 `U2` 采用同相求和电平搬移电路：`UO1` 经 $R_4=20\\,\\mathrm{k}\\Omega$、$+12\\,\\mathrm{V}$ 经 $R_5=40\\,\\mathrm{k}\\Omega$ 接入同相端，"
            "反相端 $R_6=20\\,\\mathrm{k}\\Omega$ 接地、反馈电阻 $R_7=5\\,\\mathrm{k}\\Omega$。写出其精确输出传输方程 $u_{o2}(u_{o1})$：\n\n"
            "![实验5 第二级同相求和原理图](materials/sim-figures/lab5/Lab5_02_Stage2_LevelShift_sch.png)"
        ),
        "options": [
            {"key": "A", "text": "$u_{o2}=\\dfrac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$（当 $u_{o1}=\\pm 6\\,\\mathrm{V}$ 时精准对应 $+10.0\\,\\mathrm{V}$ 与 $0.0\\,\\mathrm{V}$）"},
            {"key": "B", "text": "$u_{o2}=-\\dfrac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$（输出与输入反相）"},
            {"key": "C", "text": "$u_{o2}=\\dfrac{2}{3}u_{o1}+4.0\\,\\mathrm{V}$（未计入同相放大倍数 $1.25$）"},
            {"key": "D", "text": "$u_{o2}=u_{o1}+6.0\\,\\mathrm{V}$（输出范围为 $0\\sim +12.0\\,\\mathrm{V}$）"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "同相端叠加电位 $u_+=\\dfrac{40}{60}u_{o1}+\\dfrac{20}{60}\\times 12=\\dfrac{2}{3}u_{o1}+4.0\\,\\mathrm{V}$；同相增益 $A_+=1+5/20=1.25$；相乘即得 $u_{o2}=\\dfrac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$，独立仿真游标实测 $-0.9\\,\\mathrm{mV}\\sim +9.972\\,\\mathrm{V}$。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L5-R03",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.3 · 实用反相积分器 R10 作用",
        "searchKeyword": "实用积分器 R10 51kΩ C1 100nF 防偏置饱和 线性度",
        "stemMarkdown": (
            "实验 5 第三级反相积分器 `U3` 在积分电容 $C_1=100\\,\\mathrm{nF}$ 两端并联了电阻 $R_{10}=51\\,\\mathrm{k}\\Omega$。"
            "关于该并联电阻 $R_{10}$ 的作用与线性度影响，表述完全准确的是？"
        ),
        "options": [
            {"key": "A", "text": "限制直流闭环增益为 $-R_{10}/R_8\\approx -10$ 防止运放输入偏置电流引起积分饱和；时间常数 $\\tau_{\\mathrm{DC}}=5.1\\,\\mathrm{ms}=10.2(T/2)$，线性度相对理想直线偏差仅 $0.08\\%$"},
            {"key": "B", "text": "$R_{10}$ 用于提高积分器在 $1\\,\\mathrm{kHz}$ 下的高频电压放大倍数"},
            {"key": "C", "text": "$R_{10}$ 会使三角波斜边严重弯曲，理想情况必须将 $R_{10}$ 设为 $1\\,\\mathrm{k}\\Omega$"},
            {"key": "D", "text": "$R_{10}$ 仅起限流保护作用，对直流稳定性无影响"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "理想无并联电阻的纯积分器在直流下开环增益达 $2\\times 10^5$，微弱的失调电压与偏置电流即可使其迅速饱和；并联 $R_{10}=51\\,\\mathrm{k}\\Omega$ 满足 $\\tau_{\\mathrm{DC}}\\ge 10(T/2)$，兼顾极高线性度（误差 $0.08\\%$）与稳健直流工作点。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L5-R04",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §5.3 · 第 4 片运放 U4 双重作用",
        "searchKeyword": "U4 反相加法器 斜率翻转 +3V搬移 -12V",
        "stemMarkdown": (
            "实验 5 第三级由 `U3`（实用反相积分器）与 `U4`（单位增益反相加法器，$R_{11}=R_{13}=10\\,\\mathrm{k}\\Omega$，$R_{12}=40\\,\\mathrm{k}\\Omega$ 接 $-12\\,\\mathrm{V}$）协作完成。"
            "增设 `U4` 同时完成了哪两项关键任务？\n\n"
            "![实验5 第三级原理图与波形](materials/sim-figures/lab5/Lab5_03_Stage3_Integrator_Triangle_sch.png)"
        ),
        "options": [
            {"key": "A", "text": "一是将 `U3` 在正半周线性下降的斜率翻转为正半周线性上升、负半周线性下降；二是利用 $-12\\,\\mathrm{V}$ 电源叠加 $+3.0\\,\\mathrm{V}$ 直流把 $\\pm 3\\,\\mathrm{V}$ 对称三角波搬移至 $0\\sim +6\\,\\mathrm{V}$"},
            {"key": "B", "text": "一是将方波变换成正弦波；二是将频率加倍到 $2\\,\\mathrm{kHz}$"},
            {"key": "C", "text": "一是提供 $\\pm 6\\,\\mathrm{V}$ 稳压限幅；二是增大积分电容容量"},
            {"key": "D", "text": "仅起到电压跟随缓冲作用，不改变波形相位和直流偏置"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "由 $u_{o3}=-\\left(\\dfrac{10}{10}u_{\\mathrm{mid}}+\\dfrac{10}{40}(-12)\\right)=-u_{\\mathrm{mid}}+3.0\\,\\mathrm{V}$，既把反相积分导致的倒置斜率翻回与课件第 6 页完全一致的“正半周上升、负半周下降”，又一步到位将谷值抬升至 $0\\,\\mathrm{V}$、峰值抬升至 $+6\\,\\mathrm{V}$。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L5-R05",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §6.1 · 整机级联两项非理想微调",
        "searchKeyword": "压摆率 0.5V/us R8 5.1k 4.8k R12 40k 41k 饱和恢复",
        "stemMarkdown": (
            "在实验 5 四运放整机级联仿真中，为何需将独立第三级的 $R_8=5.1\\,\\mathrm{k}\\Omega$ 微调为 $4.8\\,\\mathrm{k}\\Omega$、并将 $R_{12}=40\\,\\mathrm{k}\\Omega$ 微调为 $41\\,\\mathrm{k}\\Omega$？\n\n"
            "![实验5 完整四通道同步实测波形](materials/sim-figures/lab5/Lab5_04_All4_Channels_Combined.png)"
        ),
        "options": [
            {"key": "A", "text": "`UA741CD` 有限压摆率（$0.5\\,\\mathrm{V/\\mu s}$）使方波梯形边沿折减约 $3\\%$ 积分面积，略降 $R_8$ 至 $4.8\\,\\mathrm{k}\\Omega$ 补足峰峰值；比较器正负饱和恢复不对称带来微弱正直流均值，略增 $R_{12}$ 至 $41\\,\\mathrm{k}\\Omega$ 令 `UO3` 谷值回归 $0\\,\\mathrm{V}$ 附近"},
            {"key": "B", "text": "因为 Multisim 中的标准电阻库没有 $5.1\\,\\mathrm{k}\\Omega$ 和 $40\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "为了改变输出波形频率，将其从 $950\\,\\mathrm{Hz}$ 校准到 $1000\\,\\mathrm{Hz}$"},
            {"key": "D", "text": "为了把 `UO2` 的幅值从 $+10\\,\\mathrm{V}$ 降到 $+6\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "微调后整机级联实时示波器读数精准达标：`UO1` $-5.984\\sim +5.992\\,\\mathrm{V}$（$-0.20\\%$），`UO2` $+0.012\\sim +9.968\\,\\mathrm{V}$（$-0.44\\%$），`UO3` $+0.096\\sim +6.046\\,\\mathrm{V}$（$-0.83\\%$）。现场实验中直接旋转电位器 `RP2` 与 `RP1` 即可完成同等校准。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L5-R06",
        "chapterId": "lab5",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验5 报告 §8.2 · 6 学时课堂实物调试",
        "searchKeyword": "MK-3A ZYMNX-1 DC耦合 RP1 RP2 逐级搭接",
        "stemMarkdown": (
            "在实验 5 实验室 6 学时实物搭接与示波器调试中，关于示波器耦合模式与板载电位器微调顺序，正确的是哪一项？"
        ),
        "options": [
            {"key": "A", "text": "示波器全部通道统一设为 **DC 耦合**、$5\\,\\mathrm{V/div}$、零点居中，逐级通电检验；级联后调 `RP2` 校准三角波峰峰值 $6.0\\,\\mathrm{V}$，再调 `RP1` 使谷值贴合 $0.00\\,\\mathrm{V}$ 基准线"},
            {"key": "B", "text": "示波器全部通道设为 AC 耦合，以免直流偏移把波形顶出屏幕"},
            {"key": "C", "text": "一次性插好所有导线直接通电，无需逐级检验"},
            {"key": "D", "text": "用万用表交流电压挡代替示波器确认三角波斜率与谷值"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "`UO2`（$0\\sim +10\\,\\mathrm{V}$）与 `UO3`（$0\\sim +6\\,\\mathrm{V}$）均包含核心直流偏置指标，若误设 AC 耦合会把两路波形强制拉成对称双向波形，彻底掩盖直流搬移是否正确。"
        ),
        "pptPage": 7,
    },
    {
        "id": "L5-R07",
        "chapterId": "lab5",
        "type": "解答题",
        "score": "10分",
        "sourceLabel": "实验5 报告 §5.1–§5.3 · 全链路元件设计与数值汇总",
        "searchKeyword": "实验5 完整参数设计 传递方程 级联误差 1%",
        "stemMarkdown": (
            "**【报告撰写拆解】** 请完整写出实验 5 选定四运放方案 C 各级核心器件选型（`U1`–`U4`）、关键阻容参数、"
            "对应传递函数以及整机级联四路通道的 Multisim 实时示波器实测数据与峰峰值相对误差。\n\n"
            "![实验5 完整四运放级联原理图](materials/sim-figures/lab5/Lab5_04_Full_Cascaded_UO2_UO3_sch.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **电路参数与传递关系**（4 片 `UA741CD`，统一 $\\pm 12\\,\\mathrm{V}$ 供电，输入 $1\\,\\mathrm{kHz}, \\pm 3\\,\\mathrm{V}$ 正弦波）：\n"
            "   - **第一级 `U1` 同相过零比较双向限幅**：$R_1=R_2=10\\,\\mathrm{k}\\Omega$，$R_3=510\\,\\Omega$，两只 `1N4733A`（$5.1\\,\\mathrm{V}$）反向串联，输出 $u_{o1}=\\pm 6.0\\,\\mathrm{V}$。\n"
            "   - **第二级 `U2` 同相求和电平搬移**：$R_4=20\\,\\mathrm{k}\\Omega, R_5=40\\,\\mathrm{k}\\Omega, R_6=20\\,\\mathrm{k}\\Omega, R_7=5\\,\\mathrm{k}\\Omega$，传输式 $u_{o2}=\\frac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$，输出 $0\\sim +10.0\\,\\mathrm{V}$。\n"
            "   - **第三级 `U3` 实用反相积分**：$R_8=4.8\\,\\mathrm{k}\\Omega$（独立 $5.1\\,\\mathrm{k}\\Omega$），$C_1=100\\,\\mathrm{nF}$，$R_{10}=51\\,\\mathrm{k}\\Omega$，$R_9=4.7\\,\\mathrm{k}\\Omega$，输出中间对称三角波 $\\pm 3.0\\,\\mathrm{V}$。\n"
            "   - **第四级 `U4` 反相斜率翻转与 $+3\\,\\mathrm{V}$ 搬移**：$R_{11}=R_{13}=10\\,\\mathrm{k}\\Omega$，$R_{12}=41\\,\\mathrm{k}\\Omega$（独立 $40\\,\\mathrm{k}\\Omega$）接 $-12\\,\\mathrm{V}$，$R_{14}=4.7\\,\\mathrm{k}\\Omega$，传输式 $u_{o3}=-u_{\\mathrm{mid}}+3.0\\,\\mathrm{V}$。\n"
            "2. **整机级联实时示波器实测**：\n"
            "   - `IN`：$-2.975\\sim +2.960\\,\\mathrm{V}$（$5.936\\,\\mathrm{V_{pp}}$，$-1.07\\%$）；\n"
            "   - `UO1`：$-5.984\\sim +5.992\\,\\mathrm{V}$（$11.976\\,\\mathrm{V_{pp}}$，$-0.20\\%$）；\n"
            "   - `UO2`：$+0.012\\sim +9.968\\,\\mathrm{V}$（$9.956\\,\\mathrm{V_{pp}}$，$-0.44\\%$）；\n"
            "   - `UO3`：$+0.096\\sim +6.046\\,\\mathrm{V}$（$5.950\\,\\mathrm{V_{pp}}$，$-0.83\\%$），正半周上升、负半周下降。"
        ),
        "pptPage": 6,
    },
]

GENERAL_QUESTIONS = [
    {
        "id": "GEN-T01",
        "chapterId": "general",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师反复强调规范",
        "sourceLabel": "通用仪器规范 · 实验 1–4 老师课堂原话",
        "searchKeyword": "四板斧 HF Reject Average 256 AutoSet Stop",
        "stemMarkdown": (
            "**【老师反复强调】** 在 Tektronix TBS1102C 双踪示波器上观测 $20\\sim 80\\,\\mathrm{mV_{pp}}$ 毫伏级正弦小信号时，“四板斧法”的完整正确配置是？"
        ),
        "options": [
            {"key": "A", "text": "Trigger Source 选稳定通道 CH1 -> Trigger Coupling 选 HF Reject -> Trigger Level 按 Set to 50% -> Acquire Mode 选 Average 256 次"},
            {"key": "B", "text": "直接按 AutoSet -> 触发耦合选 Noise Reject -> 波形抖动时按 Stop 冻结读最大值"},
            {"key": "C", "text": "Trigger Source 选 CH2 -> 触发耦合选 DC -> 采样模式选 Peak Detect"},
            {"key": "D", "text": "关闭触发功能并把水平时基调至 $100\\,\\mathrm{ms/div}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "Average 256 次可将随机噪声标准差压缩为 $1/\\sqrt{256}=1/16$；HF Reject 抑制高频毛刺且不误滤 $1\\,\\mathrm{kHz}$ 有用信号；切忌用 Stop 冻结抖动波形。"
        ),
        "pptPage": 1,
    },
    {
        "id": "GEN-R01",
        "chapterId": "general",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "通用仪器规范 · Multisim 交流源设定",
        "searchKeyword": "Multisim AC_VOLTAGE Vpk Vpp 峰值 峰峰值",
        "stemMarkdown": (
            "在 NI Multisim 14.3 中放置正弦电压源 `AC_VOLTAGE` 模拟实验 1 的 $80\\,\\mathrm{mV_{pp}}$ 与实验 5 的 $\\pm 3\\,\\mathrm{V}$（$6\\,\\mathrm{V_{pp}}$）输入时，"
            "电压源幅值参数 `Voltage (Pk)` 应分别填入多少？"
        ),
        "options": [
            {"key": "A", "text": "分别填 $40\\,\\mathrm{mV}$ 与 $3\\,\\mathrm{V}$（因为 `AC_VOLTAGE` 默认按峰值 $V_{\\mathrm{pk}}=V_{\\mathrm{pp}}/2$ 设定）"},
            {"key": "B", "text": "分别填 $80\\,\\mathrm{mV}$ 与 $6\\,\\mathrm{V}$（按峰峰值直接填入）"},
            {"key": "C", "text": "分别填 $28.3\\,\\mathrm{mV}$ 与 $2.12\\,\\mathrm{V}$（按有效值填入）"},
            {"key": "D", "text": "分别填 $160\\,\\mathrm{mV}$ 与 $12\\,\\mathrm{V}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "Multisim `AC_VOLTAGE` 面板默认为峰值 $V_{\\mathrm{pk}}$；若错填峰峰值会使输入翻倍，轻则增益读数紊乱，重则直接触发失真削波。"
        ),
        "pptPage": 1,
    },
    {
        "id": "GEN-R02",
        "chapterId": "general",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "通用仪器规范 · 1 kHz 交流测量选表",
        "searchKeyword": "万用表交流挡 示波器 1kHz 相位 失真",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "stemMarkdown": (
            "**【老师课堂提问】** 为什么测量 $1\\,\\mathrm{kHz}$ 放大电路交流增益、输入/输出波形时，不能用普通数字万用表交流电压挡替代示波器？"
        ),
        "options": [
            {"key": "A", "text": "常规万用表交流挡带宽低（常针对 $50\\,\\mathrm{Hz}$ 工频校准），在 $1\\,\\mathrm{kHz}$ 毫伏级存在明显衰减误差，且完全无法观测相位关系与波形失真"},
            {"key": "B", "text": "万用表交流挡输入电阻为零，会短路放大电路"},
            {"key": "C", "text": "万用表只能测直流电压，没有任何交流电压挡"},
            {"key": "D", "text": "示波器测量不需要接参考地线"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "模拟电子技术实验不仅关心幅值，还必须直接核对同相/反相、削顶/削底失真、叠加噪声以及峰峰值游标读数，这些均只有双踪示波器能完整呈现。"
        ),
        "pptPage": 1,
    },
    {
        "id": "GEN-R03",
        "chapterId": "general",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "通用仪器规范 · 信号源排错",
        "searchKeyword": "AFG1022 OUT1 OUT2 Output Enable 实测为准",
        "stemMarkdown": (
            "在实验室调试函数信号发生器 AFG1022 时，关于信号输入设置的四项操作描述中，完全符合实验规范的是？"
        ),
        "options": [
            {"key": "A", "text": "确认物理线插口与面板调节通道一致（如 OUT1 对 CH1）、开启 Output Enable 输出灯、设 $0\\,\\mathrm{V}$ 直流偏置，并始终以示波器 CH1 实测板端 $U_{i,\\mathrm{pp}}$ 代入公式"},
            {"key": "B", "text": "直接用函数信号发生器屏幕设定值作为公式分母 $U_i$，不需要示波器监测输入"},
            {"key": "C", "text": "测动态增益前保留测 Q 点时接上的输入端对地短路线"},
            {"key": "D", "text": "无论哪次实验，信号发生器都必须加上 $+2\\,\\mathrm{V}$ 直流偏置"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "实验 1 曾真实记录过线插 OUT2 却调 CH1 旋钮的排错案例，实验 3 更是因 $50\\,\\Omega$ 内阻与 $510\\,\\Omega$ 分压使 $150\\,\\mathrm{mV_{pp}}$ 设定在板端仅剩 $136.2\\,\\mathrm{mV_{pp}}$；以示波器实测板端输入为准是铁律。"
        ),
        "pptPage": 1,
    },
    {
        "id": "GEN-R04",
        "chapterId": "general",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "通用报告规范 · AC 与 DC 耦合跨实验对照",
        "searchKeyword": "AC耦合 DC耦合 实验1-4 实验5",
        "stemMarkdown": (
            "横向对比实验 1 至实验 5 的示波器垂直耦合设置，以下判断正确的是哪一项？"
        ),
        "options": [
            {"key": "A", "text": "实验 1、2、3（交流）、4 关注纯交流小信号叠加在直流偏置上，宜用 **AC 耦合**；实验 5 目标波形本身含核心直流电平搬移（$0\\sim +10\\,\\mathrm{V}, 0\\sim +6\\,\\mathrm{V}$），必须全通道 **DC 耦合**"},
            {"key": "B", "text": "五次实验全部必须使用 AC 耦合"},
            {"key": "C", "text": "五次实验全部必须使用 DC 耦合"},
            {"key": "D", "text": "实验 2 测 $U_{o1}$ 必须用 DC 耦合，实验 5 测 `UO2` 必须用 AC 耦合"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "耦合方式取决于被测波形的直流分量是否属于待测指标：前四次交流测试要隔除伏特级静态直流以放大观察毫伏交流；实验 5 则必须保留直流电平以验证单向方波与单向三角波谷值是否精准贴合 $0\\,\\mathrm{V}$。"
        ),
        "pptPage": 1,
    },
    {
        "id": "GEN-R05",
        "chapterId": "general",
        "type": "解答题",
        "score": "10分",
        "sourceLabel": "通用报告规范 · 报告撰写与仿真制图总规范",
        "searchKeyword": "报告模板 Multisim 无导线交叉 误差四维归因",
        "stemMarkdown": (
            "**【报告撰写总拆解】** 撰写广东工业大学《模拟电子技术实验》高质量报告（覆盖实验 1–5）时，"
            "在 Multisim 仿真电路规范、数据表格与误差归因、以及实验总结三方面应满足哪些具体要求？"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **Multisim 14.3 仿真与制图规范**：按指定型号选用真实器件（如 Zetex 2N2222A、UA741CD、1N4733A），导线必须横平竖直、无导线交叉与冗余绕弯；示波器截图采用白底清晰网格，明确标出通道配色、刻度与极值游标读数，并同步保存 `.ms14` 工程与汇总数据。\n"
            "2. **三方数据对照与四维误差归因**：将理论计算、Multisim 仿真、硬件实测并列制表并给出相对偏差；归因必须落到具体物理量——电阻公差与校准电源电压、器件模型参数差异、仪器内阻分压与末位量化、以及理想公式前提偏离（如反馈网络负载效应与运放有限压摆率）。\n"
            "3. **思考题与拓展设计闭环**：逐条完整回应教材思考题、课件数据处理项及老师课堂口述新增问题；凡涉及电路改进设计（如实验 2 1.5 倍改进、实验 4 电流串联、实验 5 波形变换），均须给出公式推导、静态点不变验证、关键波形极值与多工况验证表。"
        ),
        "pptPage": 1,
    },
]
