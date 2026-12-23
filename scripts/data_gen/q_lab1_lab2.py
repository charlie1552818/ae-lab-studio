"""Lab 1 (Common-Emitter Single-Stage Amp) and Lab 2 (Two-Stage RC-Coupled Amp) questions.
Covers EVERY report section AND EVERY teacher-posed question (verbatim oral + slide + textbook + extension).
"""

LAB1_QUESTIONS = [
    # ---------- Lab 1: Teacher Oral & Slide / Textbook Core Questions ----------
    {
        "id": "L1-T01",
        "chapterId": "lab1",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "老师新增必证题",
        "sourceLabel": "实验1 课件思考题3 · 老师课堂原话新增",
        "searchKeyword": "旁路电容 CE 断开 Au Ri Ro 公式证明",
        "relatedProblemId": "prob-lab1-ce-proof",
        "stemMarkdown": (
            "**【老师课堂新增思考题】** 若将实验 1 共射单管放大电路中的发射极旁路电容 $C_E$ 断开，"
            "该电路的电压放大倍数 $A_u$、输入电阻 $R_i$ 和输出电阻 $R_o$ 将如何变化？\n\n"
            "> 老师课堂要求：必须用包含 $R_{E,\\mathrm{ac}}$ 与 $r_{ce}$ 的小信号公式及实验/仿真数据定量证明，不能仅写定性结论。\n\n"
            "![实验1 断开CE空载电路与波形](materials/sim-figures/lab1/Lab1_03_CE_Off_NoLoad_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "**【公式推导与定量证明】**\n\n"
            "1. **静态工作点不变**：直流稳态下电容开路，接通或断开 $C_E$ 时直流发射极电阻恒为 $R_{e1}+R_{e2}=1.1\\,\\mathrm{k}\\Omega$，$U_{BQ},U_{CQ},U_{EQ}$ 与 $I_{EQ},I_{CQ}$ 严格不变。\n"
            "2. **电压放大倍数 $|A_u|$ 大幅下降**：由小信号增益公式\n"
            "$$A_u\\approx -\\frac{\\beta R'_L}{r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}}\\approx -\\frac{R'_L}{r_e+R_{E,\\mathrm{ac}}}$$\n"
            "接入 $C_E$ 时 $R_{E,\\mathrm{ac}}=R_{e1}=100\\,\\Omega$，分母 $r_e+R_{E,\\mathrm{ac}}\\approx 116.5\\,\\Omega$；断开 $C_E$ 后 $R_{E,\\mathrm{ac}}=R_{e1}+R_{e2}=1.1\\,\\mathrm{k}\\Omega$，分母增至 $1116.5\\,\\Omega$（约 $9.58$ 倍）。空载 $|A_u|$ 仿真由 $20.314$ 降至 $2.137$（降 $89.5\\%$），硬件实测由 $18.785$ 降至 $2.115$（降 $88.7\\%$）。\n"
            "3. **输入电阻 $R_i$ 明显增大并趋近 $R_b$**：由\n"
            "$$R_i=R_{b1}\\parallel R_{b2}\\parallel\\bigl[r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}\\bigr]$$\n"
            "基极看入阻抗由 $25.95\\,\\mathrm{k}\\Omega$ 增至 $246.95\\,\\mathrm{k}\\Omega$，与 $R_b=R_{b1}\\parallel R_{b2}=9.56\\,\\mathrm{k}\\Omega$ 并联后，仿真 $R_i$ 由 $6.943\\,\\mathrm{k}\\Omega$ 升至 $9.189\\,\\mathrm{k}\\Omega$（$+32.3\\%$），理论由 $6.97\\,\\mathrm{k}\\Omega$ 升至 $9.21\\,\\mathrm{k}\\Omega$。\n"
            "4. **输出电阻 $R_o$ 略微增大但近似仍等于 $R_c$**：计入 Early 电阻 $r_{ce}=V_{AF}/I_{CQ}\\approx 66.3\\,\\mathrm{k}\\Omega$，晶体管侧输出阻抗为\n"
            "$$R_{o,\\mathrm{BJT}}\\approx r_{ce}\\left(1+\\frac{\\beta R_{E,\\mathrm{ac}}}{r_{be}+R_{E,\\mathrm{ac}}+R_b\\parallel R_s}\\right)+R_{E,\\mathrm{ac}}$$\n"
            "断开 $C_E$ 使 $R_{o,\\mathrm{BJT}}$ 由约 $465\\,\\mathrm{k}\\Omega$ 升至数 $\\mathrm{M}\\Omega$，与 $R_c=2.4\\,\\mathrm{k}\\Omega$ 并联后，仿真 $R_o$ 仅由 $2.388\\,\\mathrm{k}\\Omega$ 微增至 $2.398\\,\\mathrm{k}\\Omega$（$+0.4\\%$）。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-T02",
        "chapterId": "lab1",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P78思考题1",
        "sourceLabel": "实验1 课件思考题 · 教材 P78 第 1 题",
        "searchKeyword": "饱和失真 截止失真 静态工作点 底部削平 顶部削平",
        "relatedProblemId": "prob-lab1-distortion",
        "stemMarkdown": (
            "**【教材 P78 思考题 1】** 为什么晶体管放大电路静态工作点设置不合理时，将会产生饱和失真或截止失真？"
            "结合实验 1 共射反相电路的 Multisim 仿真数据说明两种失真各自削平输出波形的哪一半周。\n\n"
            "![实验1 饱和失真仿真波形](materials/sim-figures/lab1/Lab1_07_Distortion_Saturation_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "**【解析与仿真佐证】**\n\n"
            "1. 晶体管实现线性不失真放大，须在整个交流周期内始终处于发射结正偏、集电结反偏的放大区。最大不失真输出峰值受下式双向约束：\n"
            "$$\\widehat{U}_{o,\\max}\\le\\min\\{I_{CQ}R'_L,\\; U_{CEQ}-U_{CE,\\mathrm{sat}}\\}$$\n"
            "2. **饱和失真（Q 点过高）**：当 $R_{b1}$ 偏小导致 $U_{BQ},I_{CQ}$ 偏大、$U_{CEQ}$ 偏小时，输入正半周使 $i_B,i_C$ 增大并撞入饱和区，因共射电路输出与输入反相，输出电压 $u_o$ 的**负半周底部被削平**。Multisim 仿真将 $R_{b1}$ 改为 $22\\,\\mathrm{k}\\Omega$（$U_{CEQ}=1.027\\,\\mathrm{V}$），输入 $240\\,\\mathrm{mV_{pp}}$ 带载时底部削平于 $-1.008\\,\\mathrm{V}$，正峰达 $+1.465\\,\\mathrm{V}$。\n"
            "3. **截止失真（Q 点过低）**：当 $R_{b1}$ 过大导致 $I_{CQ}$ 过小时，输入负半周使发射结退出导通、$i_C\\to 0$ 进入截止区，共射反相输出 $u_o$ 的**正半周顶部被削平**。Multisim 仿真将 $R_{b1}$ 改为 $160\\,\\mathrm{k}\\Omega$（$I_{CQ}=0.218\\,\\mathrm{mA}$），输出顶部削平于 $+0.302\\,\\mathrm{V}$，负峰达 $-0.796\\,\\mathrm{V}$。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-T03",
        "chapterId": "lab1",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P78思考题2",
        "sourceLabel": "实验1 课件思考题 · 教材 P78 第 2 题",
        "searchKeyword": "提高不失真放大倍数 Re 旁路 Rc 恒流源负载",
        "stemMarkdown": (
            "**【教材 P78 思考题 2】** 晶体管单级放大电路希望在不失真条件下提高信号放大倍数，可以采用哪些具体电路方法？请结合增益公式说明注意事项。"
        ),
        "options": [],
        "answerMarkdown": (
            "由共射中频增益公式 $A_u\\approx -\\dfrac{\\beta(R_c\\parallel R_L)}{r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}}$，可采取以下四类方法：\n"
            "1. **减小未旁路射极交流电阻 $R_{E,\\mathrm{ac}}$**：例如接入旁路电容 $C_E$ 或用隔直电容串联并联电阻降低 $R_{e1}$ 交流阻值，同时保持直流 $Q$ 点稳定不变。\n"
            "2. **适度增大集电极负载 $R_c$ 或提高外接负载 $R_L$**：须同步核查静态 $U_{CQ}=V_{CC}-I_{CQ}R_c$，防止 $U_{CEQ}$ 过小触发饱和失真。\n"
            "3. **选用更高 $\\beta$ 晶体管或适度提高 $I_{CQ}$**：增大 $I_{CQ}$ 可减小 $r_e=U_T/I_{CQ}$ 与 $r_{be}$，但同时要控制功耗并保持上下摆幅余量。\n"
            "4. **采用恒流源有源负载或改用多级放大电路**：在集成电路中以高动态电阻恒流源替代 $R_c$，或在单级增益受限时改用两级级联架构。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-T04",
        "chapterId": "lab1",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P83思考题1-2",
        "sourceLabel": "实验1 课件思考题 · 教材 P83 第 1、2 题",
        "searchKeyword": "带载增益降低 输入电阻高 输出电阻低 戴维南",
        "relatedProblemId": "prob-lab1-ri-ro",
        "stemMarkdown": (
            "**【教材 P83 思考题 1 & 2】** 为什么晶体管单级放大电路带负载时的电压放大倍数比空载时低？"
            "实际电压放大电路希望输入电阻 $R_i$ 高还是低？希望输出电阻 $R_o$ 高还是低？结合实验 1 数据加以说明。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **带载增益降低原因**：交流通路中负载 $R_L$ 经耦合电容 $C_2$ 直接与 $R_c$ 并联，交流等效负载由 $R_c$ 减小为 $R'_L=R_c\\parallel R_L<R_c$。同一输入下 $\\dot{I}_c$ 基本不变，故输出电压减小，比例为 $\\dfrac{|A_{u,\\mathrm{L}}|}{|A_{u,\\mathrm{NL}}|}=\\dfrac{R_L}{R_o+R_L}$。实验 1 中 $R_c=R_L=2.4\\,\\mathrm{k}\\Omega$，理论比值 $0.500$，仿真 $0.5013$（降 $49.87\\%$），实测 $0.5272$（降 $47.28\\%$）。\n"
            "2. **对 $R_i$ 与 $R_o$ 的期望**：常规电压放大器希望 **$R_i$ 尽量高、$R_o$ 尽量低**。\n"
            "   - 由 $U_i=\\dfrac{R_i}{R_s+R_i}U_s$，高 $R_i$ 减少从前级或信号源抽取的电流与内阻分压损失，送入放大级的有效信号更大；\n"
            "   - 由 $U_L=\\dfrac{R_L}{R_o+R_L}U_{o,\\mathrm{NL}}$，低 $R_o$ 减小输出内阻压降，接入不同负载时输出电压波动更小、带负载能力更强。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-T05",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 1",
        "searchKeyword": "静态工作点 全程导通 动态电阻 re",
        "stemMarkdown": (
            "**【老师课堂提问】** 即使三极管始终处于全程导通、没有出现截止失真与饱和失真，静态工作点 $Q$ 是否仍然重要？原因是什么？"
        ),
        "options": [
            {"key": "A", "text": "仍然重要；在放大区内抬高 $I_{EQ}$ 会减小发射结动态电阻 $r_e=U_T/I_{EQ}$ 与 $r_{be}$，增大交流电流与放大能力"},
            {"key": "B", "text": "不再重要；只要没有削顶削底，静态电流大小对电压放大倍数与输入电阻没有任何影响"},
            {"key": "C", "text": "只影响直流功耗；因为交流通路中直流电源接地，小信号参数与静态工作点完全无关"},
            {"key": "D", "text": "只需要尽量压低 $I_{CQ}$；因为静态电流越小，发射结斜率越陡，电压增益越高"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "老师课堂重点强调：发射结伏安特性为指数曲线，工作点沿曲线上移使斜率增大、动态电阻 $r_e=U_T/I_{EQ}$ 减小，相同交流输入电压将产生更大的基极与集电极交流电流，因此静态工作点在无失真区内依然直接决定小信号增益、输入电阻与动态摆幅上限。"
        ),
        "pptPage": 7,
    },
    {
        "id": "L1-T06",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 8–9",
        "searchKeyword": "CE 1.5V 故障排查 借用对称电容 47uF",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 1 接入 $C_E$、空载输入 $80\\,\\mathrm{mV_{pp}}/1\\,\\mathrm{kHz}$ 时，若测得输出峰峰值低于课堂合格线 $1.5\\,\\mathrm{V_{pp}}$，按照老师规定的现场排查流程，第一步应当怎么做？"
        ),
        "options": [
            {"key": "A", "text": "立刻更换整块实验电路板并重新焊接三极管"},
            {"key": "B", "text": "先判断 $C_E$ 老化或接触异常，断开原 $C_E$ 实线后用短导线借用同板对称位置的旁路电容，仍不足再换 $\\ge 47\\,\\mu\\mathrm{F}$ 分立电解电容（注意正负）"},
            {"key": "C", "text": "把信号发生器输入幅值强行调高到 $200\\,\\mathrm{mV_{pp}}$ 凑够 $1.5\\,\\mathrm{V_{pp}}$"},
            {"key": "D", "text": "把示波器改为直流耦合并按 Stop 冻结最大峰值"},
        ],
        "answerKeys": ["B"],
        "answerMarkdown": (
            "**答案：B**\n\n"
            "实验 1 课堂要求不直接换整块板：优先怀疑旁路电容 $C_E$ 容值退化或接触不良，按“断开原 $C_E$ -> 短导线借用板上对称电容 -> 更换 $\\ge 47\\,\\mu\\mathrm{F}$ 分立电解电容并核对正接正、负接负”三步排查，直到空载输出超过 $1.5\\,\\mathrm{V_{pp}}$（实测最终达 $1.608\\,\\mathrm{V_{pp}}$）。"
        ),
        "pptPage": 1,
    },
    {
        "id": "L1-T07",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 6–7",
        "searchKeyword": "输入电阻 欧姆挡 耦合电容 Rs 5.1kΩ",
        "stemMarkdown": (
            "**【老师课堂提问】** 测量实验 1 输入电阻 $R_i$ 时，为什么不能直接用万用表欧姆挡测量，且串联法外接电阻 $R_s$ 要选 $5.1\\,\\mathrm{k}\\Omega$ 而不是直接利用信号发生器自带的 $50\\,\\Omega$ 内阻？"
        ),
        "options": [
            {"key": "A", "text": "输入端串联隔直电容 $C_1$ 使直流欧姆挡呈开路读数无穷大；若 $R_s$ 仅 $50\\,\\Omega$ 则与数千欧 $R_i$ 悬殊百倍，$R_s$ 分压仅几毫伏会被噪声淹没，选同量级 $5.1\\,\\mathrm{k}\\Omega$ 分压才均衡"},
            {"key": "B", "text": "万用表欧姆挡输出电压太高会直接击穿 9013 三极管，且信号发生器没有内阻"},
            {"key": "C", "text": "选 $5.1\\,\\mathrm{k}\\Omega$ 是为了把交流输入电压放大两倍以方便示波器触发"},
            {"key": "D", "text": "串联 $R_s$ 后会改变晶体管静态工作点，必须选大电阻限制基极直流电流"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "耦合电容 $C_1$ 隔断直流导致万用表欧姆挡无法测得交流输入电阻；串联分压法公式 $R_i=R_s\\dfrac{U_i}{U_s-U_i}$ 的分母为 $U_s-U_i$，若 $R_s\\ll R_i$ 则 $U_s\\approx U_i$，微小读数误差会被分母剧烈放大。选用与 $R_i$（实测 $5.90\\,\\mathrm{k}\\Omega$）同量级的 $R_s=5.1\\,\\mathrm{k}\\Omega$ 使分压比接近 $1:1$，精度最高。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L1-T08",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 8",
        "searchKeyword": "输出电阻 A点 B点 接CE 戴维南等效",
        "stemMarkdown": (
            "**【老师课堂提问】** 测量实验 1 输出电阻 $R_o$ 时，为什么要将信号源从 B 点改回 A 点直接接入，并且保持旁路电容 $C_E$ 接入？"
        ),
        "options": [
            {"key": "A", "text": "绕过 $R_s$ 衰减并维持较高增益，使空载 $U_{OC}$ 与带载 $U_L$ 幅值尽量大，从而提高示波器测量信噪比"},
            {"key": "B", "text": "从 B 点输入会使集电极负载电阻 $R_c$ 断开，导致无法带载"},
            {"key": "C", "text": "只有接入 $C_E$ 时三极管才处于放大区，断开 $C_E$ 电路会截止"},
            {"key": "D", "text": "从 A 点接入能把输出电阻 $R_o$ 减小一半，方便满足指标"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "测 $R_o$ 是对输出端口做戴维南等效（$R_o=R_L(U_{OC}/U_L-1)$），测量都在输出端进行；改回 A 端绕过 $R_s=5.1\\,\\mathrm{k}\\Omega$ 分压并保持 $C_E$ 接入，可让 $U_{OC}$ 达到约 $1.6\\,\\mathrm{V_{pp}}$、$U_L$ 达到约 $0.82\\,\\mathrm{V_{pp}}$，大幅降低相对测量误差。"
        ),
        "pptPage": 6,
    },
    {
        "id": "L1-T09",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 4",
        "searchKeyword": "直流电源 12V 两个原因 能量守恒",
        "stemMarkdown": (
            "**【老师课堂提问】** 为什么放大电路必须接入 $+12\\,\\mathrm{V}$ 直流电源？以下哪项完整概括了老师课堂要求的两个根本原因？"
        ),
        "options": [
            {"key": "A", "text": "一是在三极管发射结与集电结建立合适的静态工作点使其进入放大区；二是按能量守恒为交流输出信号提供放大所需的能量并决定输出摆幅上限"},
            {"key": "B", "text": "一是提高耦合电容的耐压值；二是给信号发生器供电"},
            {"key": "C", "text": "一是抵消实验板上的寄生电感；二是降低输入电阻"},
            {"key": "D", "text": "一是让三极管工作在饱和开关状态；二是消除电源纹波"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "有源放大器不会凭空创造能量：直流电源一方面通过偏置网络建立合适静态工作点 $Q$ 保证三极管全程工作在放大区，另一方面作为能量源把直流电能受控转换为增大的交流信号能量。"
        ),
        "pptPage": 7,
    },
    {
        "id": "L1-T10",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验1 老师课堂原话 · 片段 2",
        "searchKeyword": "9013 2N2222A Zetex Multisim 替代模型",
        "stemMarkdown": (
            "**【老师课堂强调】** 实验 1 硬件板载三极管型号为 9013，而在 NI Multisim 14.3 仿真中老师指定采用哪一款替代模型？"
        ),
        "options": [
            {"key": "A", "text": "2N2222A（Zetex 厂商模型），因库中无国产 9013 原厂模型且该版本特性与 9013 最接近"},
            {"key": "B", "text": "任意理想三极管模型 BJT_NPN_VIRTUAL，参数均无需设定"},
            {"key": "C", "text": "PNP 型 2N2907 模型，直接对调电源极性即可"},
            {"key": "D", "text": "达林顿管 TIP122 模型，可获得更高电压增益"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "Multisim 14.3 默认库未收录国产 9013；按实验指导课件与老师课堂指定，选用 Zetex 版 2N2222A（$\\beta_F=220, V_{AF}=104\\,\\mathrm{V}$）作替代模型，仿真静态与动态结果与硬件实测吻合良好。"
        ),
        "pptPage": 5,
    },

    # ---------- Lab 1: Report-Writing Decomposed Questions ----------
    {
        "id": "L1-R01",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §3.1 · 偏置电路与戴维南等效",
        "searchKeyword": "Rb1 47k Rb2 12k 戴维南 VTH Rb",
        "stemMarkdown": (
            "在实验 1 分压偏置电路中，$V_{CC}=+12\\,\\mathrm{V}$，$R_{b1}=47\\,\\mathrm{k}\\Omega$，$R_{b2}=12\\,\\mathrm{k}\\Omega$。"
            "基极偏置网络的戴维南等效开路电压 $V_{\\mathrm{TH}}$ 与等效内阻 $R_b$ 分别约为多少？"
        ),
        "options": [
            {"key": "A", "text": "$V_{\\mathrm{TH}}\\approx 2.44\\,\\mathrm{V}$，$R_b\\approx 9.56\\,\\mathrm{k}\\Omega$"},
            {"key": "B", "text": "$V_{\\mathrm{TH}}\\approx 9.56\\,\\mathrm{V}$，$R_b\\approx 59.0\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "$V_{\\mathrm{TH}}\\approx 3.06\\,\\mathrm{V}$，$R_b\\approx 12.0\\,\\mathrm{k}\\Omega$"},
            {"key": "D", "text": "$V_{\\mathrm{TH}}\\approx 1.74\\,\\mathrm{V}$，$R_b\\approx 2.40\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$$V_{\\mathrm{TH}}=12\\times\\frac{12}{47+12}=2.44\\,\\mathrm{V},\\qquad R_b=\\frac{47\\times 12}{47+12}=9.56\\,\\mathrm{k}\\Omega$$\n"
            "接入晶体管后因基极电流 $I_{BQ}$ 在 $R_b$ 上产生压降，实测 $U_{BQ}=2.21\\,\\mathrm{V}$、仿真 $2.372\\,\\mathrm{V}$，均略低于空载 $2.44\\,\\mathrm{V}$。"
        ),
        "pptPage": 8,
    },
    {
        "id": "L1-R02",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §3.1 · 旁路电容容量澄清",
        "searchKeyword": "CE 100uF 47uF 容抗 1kHz 影响",
        "stemMarkdown": (
            "实验 1 实物实验板丝印与新版教材标注 $C_E=100\\,\\mu\\mathrm{F}$，而旧版课件曾印作 $47\\,\\mu\\mathrm{F}$。"
            "在工作频率 $f=1\\,\\mathrm{kHz}$ 下，两者容抗及对中频电压放大倍数的影响判断正确的是哪一项？"
        ),
        "options": [
            {"key": "A", "text": "容抗分别为 $1.59\\,\\Omega$ 与 $3.39\\,\\Omega$，均远小于 $R_{e1}+r_e\\approx 116.5\\,\\Omega$，对中频增益影响不足 $1.5\\%$"},
            {"key": "B", "text": "$47\\,\\mu\\mathrm{F}$ 容抗大于 $100\\,\\Omega$，会使电压放大倍数直接减半"},
            {"key": "C", "text": "电容容量加倍会使直流静态电流 $I_{EQ}$ 同步加倍"},
            {"key": "D", "text": "两个容值在 $1\\,\\mathrm{kHz}$ 下均相当于开路，必须改用 $1000\\,\\mu\\mathrm{F}$ 电容"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "按 $X_C=1/(2\\pi f C)$ 计算，$100\\,\\mu\\mathrm{F}$ 对应 $1.59\\,\\Omega$，$47\\,\\mu\\mathrm{F}$ 对应 $3.39\\,\\Omega$，相比 $R_{e1}+r_e\\approx 116.5\\,\\Omega$ 均可视作中频近似短路，增益差异不足 $1.5\\%$；仿真统一按实物板丝印取 $100\\,\\mu\\mathrm{F}$。"
        ),
        "pptPage": 8,
    },
    {
        "id": "L1-R03",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.1 · 在路二极管挡检查",
        "searchKeyword": "二极管挡 在路测量 9013 E-B C-E 偏置分流",
        "stemMarkdown": (
            "实验 1 上电前用数字万用表二极管挡在路检查板载 9013 三极管，测得红 B 黑 C 为 $0.716\\,\\mathrm{V}$、红 B 黑 E 为 $0.717\\,\\mathrm{V}$、红 C 黑 B 为 `OL`，"
            "但红 E 黑 B 读数为 $3.234\\,\\mathrm{V}$、红 C 黑 E 读数为 $2.710\\,\\mathrm{V}$ 而非 `OL`。正确的判断是？"
        ),
        "options": [
            {"key": "A", "text": "三极管正常；因芯片焊在板上，板载偏置与集电极外围电阻支路分流导致 E-B、C-E 呈现有限压降读数"},
            {"key": "B", "text": "三极管发射结已反向击穿，必须拆下更换新管"},
            {"key": "C", "text": "该管为 PNP 型晶体管，红黑表笔极性全部测反"},
            {"key": "D", "text": "万用表电池电量耗尽，必须换成 200 Ω 欧姆挡复测"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "在路测试时，万用表测试电流可经 $R_{b1},R_{b2},R_c,R_{e1},R_{e2}$ 与电源轨形成旁路，使 E-B、C-E 显示约 $2.7\\sim 3.2\\,\\mathrm{V}$ 有限读数；只要 B-E、B-C 正向均在 $0.7\\,\\mathrm{V}$ 左右且 C-B 反向为 `OL`，即可确认 NPN 硅管两个 PN 结正常。"
        ),
        "pptPage": 10,
    },
    {
        "id": "L1-R04",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.1 · 静态电位与放大区判别",
        "searchKeyword": "静态实测 UBQ UCQ UEQ UCEQ 放大区",
        "stemMarkdown": (
            "实验 1 硬件实测静态电位为 $U_{BQ}=2.21\\,\\mathrm{V}$、$U_{CQ}=8.01\\,\\mathrm{V}$、$U_{EQ}=1.59\\,\\mathrm{V}$，"
            "据此求得的 $U_{BEQ}$、$U_{CEQ}$ 及工作区域判断完全正确的是哪一项？"
        ),
        "options": [
            {"key": "A", "text": "$U_{BEQ}=0.62\\,\\mathrm{V}$，$U_{CEQ}=6.42\\,\\mathrm{V}$，满足 $U_{CQ}>U_{BQ}>U_{EQ}$，处于线性放大区且接近 $V_{CC}/2$ 中点"},
            {"key": "B", "text": "$U_{BEQ}=5.80\\,\\mathrm{V}$，$U_{CEQ}=6.42\\,\\mathrm{V}$，处于饱和区"},
            {"key": "C", "text": "$U_{BEQ}=0.62\\,\\mathrm{V}$，$U_{CEQ}=9.60\\,\\mathrm{V}$，处于截止区"},
            {"key": "D", "text": "$U_{BEQ}=-0.62\\,\\mathrm{V}$，$U_{CEQ}=5.80\\,\\mathrm{V}$，发射结反偏"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$U_{BEQ}=2.21-1.59=0.62\\,\\mathrm{V}$（发射结正偏），$U_{CEQ}=8.01-1.59=6.42\\,\\mathrm{V}$（集电结反偏），$U_{CEQ}$ 接近 $V_{CC}/2=6\\,\\mathrm{V}$，为动态对称摆幅留出充足空间。"
        ),
        "pptPage": 10,
    },
    {
        "id": "L1-R05",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.1 · ICQ 与 IEQ 微差成因",
        "searchKeyword": "ICQ 1.663mA IEQ 1.445mA 电阻公差",
        "stemMarkdown": (
            "实验 1 硬件实测按给定阻值算得 $I_{EQ}=1.59/1.1=1.445\\,\\mathrm{mA}$，而 $I_{CQ}=(12-8.01)/2.4=1.663\\,\\mathrm{mA}$，"
            "出现表观 $I_{CQ}>I_{EQ}$ 约 $0.217\\,\\mathrm{mA}$。在报告误差分析中，最合理的解释是？"
        ),
        "options": [
            {"key": "A", "text": "物理上始终满足 $I_E=I_C+I_B$；表观差值源于实验板 $R_c$ 与 $R_{e1}/R_{e2}$ 实际电阻公差以及实际板端电源电压微偏于 $12.00\\,\\mathrm{V}$"},
            {"key": "B", "text": "说明该 9013 三极管基极电流 $I_B$ 为负值，出现了反向增益"},
            {"key": "C", "text": "说明旁路电容 $C_E$ 在直流下漏走了 $0.217\\,\\mathrm{mA}$ 电流"},
            {"key": "D", "text": "说明静态测量时输入端短路线没有接好"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "由两个独立支路电压分别除以各自给定阻值求电流时，只要 $R_c$ 或 $R_{e2}$ 存在 $3\\%\\sim 5\\%$ 标印公差或板端电源略高于 $12\\,\\mathrm{V}$，就可能出现表观 $I_{CQ}$ 略大于 $I_{EQ}$，绝不可据此推断基极电流为负。"
        ),
        "pptPage": 10,
    },
    {
        "id": "L1-R06",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.2 & §6 · 归一化输出电阻",
        "searchKeyword": "输出电阻 归一化增益法 2.153kΩ 2.329kΩ",
        "stemMarkdown": (
            "实验 1 硬件实测接入 $C_E$ 时，空载板端输入 $85.6\\,\\mathrm{mV_{pp}}$、输出 $1.608\\,\\mathrm{V_{pp}}$（$|A_{u,\\mathrm{NL}}|=18.785$）；"
            "接入 $R_L=2.4\\,\\mathrm{k}\\Omega$ 后板端输入略变为 $82.4\\,\\mathrm{mV_{pp}}$、输出 $816\\,\\mathrm{mV_{pp}}$（$|A_{u,\\mathrm{L}}|=9.903$）。"
            "采用消除输入波动的归一化增益法算得的输出电阻 $R_o$ 约为多少？"
        ),
        "options": [
            {"key": "A", "text": "$2.153\\,\\mathrm{k}\\Omega$"},
            {"key": "B", "text": "$2.329\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "$4.553\\,\\mathrm{k}\\Omega$"},
            {"key": "D", "text": "$1.265\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "归一化增益法：\n"
            "$$R_{o,\\text{归一化}}=R_L\\left(\\frac{|A_{u,\\mathrm{NL}}|}{|A_{u,\\mathrm{L}}|}-1\\right)=2.4\\times\\left(\\frac{18.785}{9.903}-1\\right)=2.153\\,\\mathrm{k}\\Omega$$\n"
            "B 项 $2.329\\,\\mathrm{k}\\Omega$ 是未扣减输入幅值 $3.7\\%$ 波动的直接电压比结果；输入归一化处理更加严谨。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L1-R07",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §6 · 误差收敛规律",
        "searchKeyword": "断开CE 相对仿真偏差 -1.03% -7.53% 局部负反馈",
        "stemMarkdown": (
            "实验 1 中，接入 $C_E$ 空载时硬件实测 $|A_u|=18.785$ 相对仿真 $20.314$ 偏差为 $-7.53\\%$，"
            "而断开 $C_E$ 空载时实测 $2.115$ 相对仿真 $2.137$ 偏差缩小至仅 $-1.03\\%$。其物理根源是？"
        ),
        "options": [
            {"key": "A", "text": "断开 $C_E$ 后未旁路射极电阻增至 $1.1\\,\\mathrm{k}\\Omega\\gg r_e$，深度局部电流串联负反馈使增益主要由电阻比决定，显著削弱了 9013 与 2N2222A 之间 $\\beta,r_{be}$ 的差异"},
            {"key": "B", "text": "断开 $C_E$ 后示波器自动提高了采样率"},
            {"key": "C", "text": "断开 $C_E$ 后静态电流 $I_{CQ}$ 变为两倍，从而抵消了模型误差"},
            {"key": "D", "text": "断开 $C_E$ 后负载电阻 $R_L$ 退出电路不再产生误差"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "当 $R_{E,\\mathrm{ac}}=1.1\\,\\mathrm{k}\\Omega\\gg r_e\\approx 16.5\\,\\Omega$ 时，$A_u\\approx -R'_L/R_{E,\\mathrm{ac}}$，增益几乎与晶体管个体参数脱敏，因此硬件与仿真的相对误差骤降至 $-1.03\\%$。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-R08",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §5.2 · 串联电阻法计算 Ri",
        "searchKeyword": "Ri 计算 5.1kΩ Us 88mV Ui 47.2mV",
        "stemMarkdown": (
            "实验 1 从 B 端经 $R_s=5.1\\,\\mathrm{k}\\Omega$ 注入 $1\\,\\mathrm{kHz}$ 正弦信号，示波器实测 $U_{s,\\mathrm{pp}}=88.0\\,\\mathrm{mV}$、"
            "$U_{i,\\mathrm{pp}}=47.2\\,\\mathrm{mV}$ 且两通道同相。该状态下实测输入电阻 $R_i$ 约为多少？\n\n"
            "![实验1 输入电阻仿真波形](materials/sim-figures/lab1/Lab1_05_Ri_CE_On_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "$5.900\\,\\mathrm{k}\\Omega$"},
            {"key": "B", "text": "$9.508\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "$4.410\\,\\mathrm{k}\\Omega$"},
            {"key": "D", "text": "$2.735\\,\\mathrm{k}\\Omega$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$$R_i=R_s\\frac{U_{i,\\mathrm{pp}}}{U_{s,\\mathrm{pp}}-U_{i,\\mathrm{pp}}}=5.1\\times\\frac{47.2}{88.0-47.2}=5.1\\times\\frac{47.2}{40.8}=5.900\\,\\mathrm{k}\\Omega$$\n"
            "实测偏低于仿真 $6.943\\,\\mathrm{k}\\Omega$（$-15.02\\%$），主要来自 9013 较低的 $\\beta$ 与工作点以及分母 $U_s-U_i$ 对峰峰值微小误差的敏感性。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L1-R09",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §4.1 · 电路板印刷规则",
        "searchKeyword": "实验板 实线 虚线 跨接导线",
        "stemMarkdown": (
            "关于实验 1 及后续课程实验板的印刷连线规则，以下说法正确的是哪一项？"
        ),
        "options": [
            {"key": "A", "text": "板面实线表示内部已连通无需另接导线；板面虚线表示默认未连通，需按实验步骤用导线跨接"},
            {"key": "B", "text": "板面虚线表示内部已接通，实线表示需要外接导线"},
            {"key": "C", "text": "板面所有实线和虚线都只是装饰边框，全部节点都要重新接线"},
            {"key": "D", "text": "板面虚线代表接地线，上电前必须全部短接到 GND"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "2026-09-22 现场确认：实验板实线已在 PCB 内部联通，虚线为可按工况选接的断口（如 $C_E$、$R_L$、跨级反馈 $C_f/R_f$、差动双尾选择端），按实验步骤插接或拔除导线即可切换工况。"
        ),
        "pptPage": 8,
    },
    {
        "id": "L1-R10",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §7 · 截止失真仿真判定",
        "searchKeyword": "截止失真 Rb1 160kΩ 顶部削平",
        "stemMarkdown": (
            "在实验 1 Multisim 失真验证中，保持输入为 $240\\,\\mathrm{mV_{pp}}$、带载 $2.4\\,\\mathrm{k}\\Omega$，将 $R_{b1}$ 由 $47\\,\\mathrm{k}\\Omega$ 增大到 $160\\,\\mathrm{k}\\Omega$。"
            "此时静态点与输出波形会出现什么现象？\n\n"
            "![实验1 截止失真仿真波形](materials/sim-figures/lab1/Lab1_08_Distortion_Cutoff_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "$Q$ 点压低（$I_{CQ}$ 降至 $0.218\\,\\mathrm{mA}, U_{CQ}=11.477\\,\\mathrm{V}$），输出正半周顶部削平于 $+0.302\\,\\mathrm{V}$，呈截止失真"},
            {"key": "B", "text": "$Q$ 点抬高（$U_{CEQ}$ 降至 $1.0\\,\\mathrm{V}$），输出负半周底部削平，呈饱和失真"},
            {"key": "C", "text": "输出幅值线性翻倍且正负半周完全对称"},
            {"key": "D", "text": "输出与输入由反相变为同相"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "增大上偏置电阻 $R_{b1}$ 至 $160\\,\\mathrm{k}\\Omega$ 使基极电位降至 $0.826\\,\\mathrm{V}$、静态集电极电流降至 $0.218\\,\\mathrm{mA}$，输入负半周时管子进入截止区，共射反相后在输出波形正半周出现顶部削平（$+0.302\\,\\mathrm{V}$）。"
        ),
        "pptPage": 7,
    },
    {
        "id": "L1-R11",
        "chapterId": "lab1",
        "type": "解答题",
        "score": "8分",
        "sourceLabel": "实验1 报告 §6 · 三方对比与完整误差分析",
        "searchKeyword": "实验1 报告撰写 误差分析 理论 仿真 实测",
        "relatedProblemId": "prob-lab1-qpoint",
        "stemMarkdown": (
            "**【报告撰写拆解】** 在撰写实验 1 报告第六节「实验结果分析」时，需要系统对比理论、Multisim 仿真与硬件实测数据。"
            "请写出四条有定量数据支撑的核心分析结论（覆盖理论与仿真吻合度、带载减半、断 $C_E$ 误差收敛、$R_i/R_o$ 偏差原因）。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **理论估算与 Multisim 仿真高度一致**：接入 $C_E$ 空载 $-20.60$ vs $-20.314$、断开 $C_E$ 空载 $-2.150$ vs $-2.137$、$R_i$ $6.97$ vs $6.943\\,\\mathrm{k}\\Omega$、$R_o$ $2.40$ vs $2.388\\,\\mathrm{k}\\Omega$，全项误差均在 $1.5\\%$ 以内，验证小信号模型准确。\n"
            "2. **带载增益近乎减半**：接入 $R_L=R_c=2.4\\,\\mathrm{k}\\Omega$ 后交流负载减半，实测 $|A_u|$ 由 $18.785$ 降至 $9.903$（降 $47.28\\%$），仿真由 $20.314$ 降至 $10.183$（降 $49.87\\%$）。\n"
            "3. **局部负反馈抑制器件离散性**：断开 $C_E$ 后硬件相对仿真误差由 $-7.53\\%$ 收敛至 $-1.03\\%$，证明 $R_{E,\\mathrm{ac}}=1.1\\,\\mathrm{k}\\Omega$ 使增益主要取决于外部电阻比而非三极管 $\\beta$。\n"
            "4. **$R_i$ 偏低与 $R_o$ 归一化修正**：实测 $R_i=5.900\\,\\mathrm{k}\\Omega$ 较仿真偏低 $15.02\\%$，源于 9013 较低 $\\beta$ 与分母 $U_s-U_i$ 对读数微差敏感；因空载与带载板端输入相差 $3.7\\%$（$85.6$ vs $82.4\\,\\mathrm{mV}$），采用输入归一化增益法算得 $R_o=2.153\\,\\mathrm{k}\\Omega$，有效消除了输入漂移影响。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L1-R12",
        "chapterId": "lab1",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验1 报告 §3.2 · 直流静态与交流置零辨析",
        "searchKeyword": "交流源置零短路 耦合电容直流开路 不矛盾",
        "stemMarkdown": (
            "**【老师课堂提问】** 在分析与测量静态工作点时，为什么“将交流输入信号源置零短路”与“耦合电容对直流等效开路”并不矛盾？现场测完静态后切记什么操作？"
        ),
        "options": [
            {"key": "A", "text": "前者针对理想交流电压源（$u_s=0$ 等效短路）以消除外界交流干扰，后者针对直流稳态下的电容特性；测完静态后开始动态测量前务必拆掉输入端短路线"},
            {"key": "B", "text": "两者其实矛盾，因此测静态工作点时应一直开着信号发生器输出"},
            {"key": "C", "text": "输入端短路会把基极直流电位直接拉到 $0\\,\\mathrm{V}$ 以便归零"},
            {"key": "D", "text": "动态测试时必须保留输入端短路线防止自激振荡"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "因输入耦合电容 $C_1$ 隔直，把信号输入端短接到地不会改变三极管基极直流偏置，同时杜绝杂散交流耦合进电路；进入交流动态测试前务必撤去短路线，否则信号源输出将被直接对地短路。"
        ),
        "pptPage": 10,
    },
]

LAB2_QUESTIONS = [
    # ---------- Lab 2: Teacher Oral, Slide & Extension Questions ----------
    {
        "id": "L2-T01",
        "chapterId": "lab2",
        "type": "解答题",
        "score": "12分",
        "isTeacherPicked": True,
        "teacherPickGroup": "ppt_end_hw",
        "teacherPickBadge": "课件红字拓展设计题",
        "sourceLabel": "实验2 课件思考题(3) · 老师重点拓展设计",
        "searchKeyword": "1.5倍增益 板端合法 E1 GND 316Ω 最大值和最小值",
        "relatedProblemId": "prob-lab2-1p5x",
        "stemMarkdown": (
            "**【实验 2 课件红字拓展题】** 若要在不影响两级静态工作点 $Q$ 的情况下将总电压放大倍数 $A_u$ 提高至原值的 $1.5$ 倍，"
            "结合实验板结构特点（无法串入元件，且 $R_{e1}$ 与 $R'_{e1}$ 之间无引出插孔），在 Multisim 中给出你的板端合法电路改进方案，"
            "依托公式推导理论参数，并结合输出波形的**最大值与最小值**验证无失真。\n\n"
            "![实验2 1.5倍增益改进仿真电路](materials/sim-figures/lab2/Lab2_04_Gain1p5x_BoardLegal_E1_GND_sch.png)\n"
            "![实验2 1.5倍增益改进示波器波形](materials/sim-figures/lab2/Lab2_04_Gain1p5x_BoardLegal_E1_GND_osc.png)"
        ),
        "options": [],
        "answerMarkdown": (
            "**【完整报告标准解答】**\n\n"
            "1. **板端合法拓扑**：实验板发射极仅引出 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 两个插孔。将电阻 $R_g$ 与隔直电容 $C_g=100\\,\\mu\\mathrm{F}$ 串联后跨接在 **$\\mathrm{E}_1$ 与 $\\mathrm{GND}$** 之间。直流下 $C_g$ 开路，$Q_1$（$2.26504/10.05258/1.61542\\,\\mathrm{V}$）与 $Q_2$（$2.82893/8.21268/2.15900\\,\\mathrm{V}$）五位小数完全不变；$1\\,\\mathrm{kHz}$ 下 $C_{e1}$ 与 $C_g$ 容抗均仅 $1.59\\,\\Omega\\ll 200\\,\\Omega$，交流通路中 $R_g$ 等效与 $R_{e1}$ 并联。\n"
            "2. **公式推导与选值**：保持第二级不动，要求第一级增益提升 $1.5$ 倍：\n"
            "$$\\frac{A'_{u1}}{A_{u1}}\\approx\\frac{r'_{e1}+R_{e1}}{r'_{e1}+(R_{e1}\\parallel R_g)}=1.5$$\n"
            "代入 $r'_{e1}=r_{e1}+r_{bb'}/(1+\\beta_1)\\approx 29.8\\,\\Omega$、$R_{e1}=200\\,\\Omega$，解得 $R_{e1}\\parallel R_g=\\dfrac{229.8}{1.5}-29.8=123.4\\,\\Omega$，故理论初算 $R_g=\\dfrac{200\\times 123.4}{200-123.4}\\approx 322\\,\\Omega$。计入有限容抗与 $r_{ce1}$ 微调后取 E96 标准阻值 **$R_g=316\\,\\Omega$** 串 $C_g=100\\,\\mu\\mathrm{F}$。\n"
            "3. **最大/最小值无失真验证**：在 $U_{i,\\mathrm{pp}}=25.57\\,\\mathrm{mV}$ 空载下，瞬态测得 $U_{o,\\max}=+1.9837\\,\\mathrm{V}$、$U_{o,\\min}=-2.0557\\,\\mathrm{V}$、$U_{o,\\mathrm{pp}}=4.0394\\,\\mathrm{V}$，$|A_u|=157.972$（为原值 $105.175$ 的 **$1.502\\times$**，误差 $+0.13\\%$）；示波器游标 $T_1=+1.992\\,\\mathrm{V}$、$T_2=-2.027\\,\\mathrm{V}$、$\\Delta U_o=4.020\\,\\mathrm{V_{pp}}$（为原游标 $2.675\\,\\mathrm{V_{pp}}$ 的 **$1.503\\times$**）。正负峰值差异仅 $3.5\\%$，远低于 $U_{CEQ2}\\approx 6.05\\,\\mathrm{V}$ 摆幅上限，对称无削顶削底失真。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-T02",
        "chapterId": "lab2",
        "type": "解答题",
        "score": "10分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "课件数据处理①",
        "sourceLabel": "实验2 课件数据处理 ① · Q 点差异化原因",
        "searchKeyword": "两级 Q点 差异化设计 第一级低电流 第二级中点",
        "relatedProblemId": "prob-lab2-qpoint",
        "stemMarkdown": (
            "**【课件数据处理 ①】** 实验 2 两级阻容耦合放大电路中，实测第一级 $I_{CQ1}=0.895\\,\\mathrm{mA}, U_{CEQ1}=8.41\\,\\mathrm{V}$，"
            "而第二级 $I_{CQ2}=1.960\\,\\mathrm{mA}, U_{CEQ2}=5.89\\,\\mathrm{V}$。请分析电路如此差异化设置两级静态工作点 $Q_1,Q_2$ 的原因。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **第一级采用低电流、高偏置电阻设计（$I_{CQ1}\\approx 0.90\\,\\mathrm{mA}, U_{CEQ1}\\approx 8.41\\,\\mathrm{V}$）**：第一级处理仅 $25.6\\,\\mathrm{mV_{pp}}$ 的微弱输入信号、级间输出仅约 $190\\,\\mathrm{mV_{pp}}$，无需大输出摆幅；较低工作电流配合大偏置电阻（$100\\,\\mathrm{k}\\Omega / 24\\,\\mathrm{k}\\Omega$）能够提高 $r_{be1}$ 与总输入电阻 $R_{i1}$，减轻对信号源的加载，并显著降低前级晶体管散粒噪声与静态功耗。\n"
            "2. **第二级采用中点、较大电流设计（$I_{CQ2}\\approx 1.96\\,\\mathrm{mA}, U_{CEQ2}\\approx 5.89\\,\\mathrm{V}\\approx V_{CC}/2$）**：末级需直接输出数伏级电压（空载 $2.60\\,\\mathrm{V_{pp}}$，改进后达 $4.04\\,\\mathrm{V_{pp}}$）并驱动外接负载 $R_L$；将 $U_{CEQ2}$ 置于电源中点附近可最大化上下对称不失真摆幅，较大集电极电流则提高跨导并增强带负载驱动能力。\n"
            "3. **双级均采用射极分段旁路结构**：每级均用大直流射极电阻（$1.8\\,\\mathrm{k}\\Omega / 1.13\\,\\mathrm{k}\\Omega$）强力稳定静态工作点，仅旁路下段电阻并保留小阻值未旁路电阻（$200\\,\\Omega / 130\\,\\Omega$），在稳定增益与保持较高增益之间取得工程折中。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-T03",
        "chapterId": "lab2",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P87思考题1",
        "sourceLabel": "实验2 课件思考题(1) · 教材 P87 第 1 题",
        "searchKeyword": "阻容耦合 去掉耦合电容 短接C2 饱和失效",
        "stemMarkdown": (
            "**【教材 P87 思考题 1】** 为什么两级阻容耦合交流放大电路中采用阻容耦合？可以直接去掉级间耦合电容 $C_2$ 吗？分别说明开路拆除与导线短接的后果。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **采用阻容耦合的原因**：耦合电容 $C_1,C_2,C_3$ 具有隔直通交特性，能将各级直流偏置彻底隔离，使两级静态工作点相互独立、便于分级设计与调试；同时在中频段（$10\\,\\mu\\mathrm{F}@1\\,\\mathrm{kHz}$ 容抗仅 $15.9\\,\\Omega$）低损耗传递交流信号，结构简单成本低。\n"
            "2. **不能直接去掉 $C_2$**：\n"
            "   - 若直接拆除使级间**开路**，第一级放大后的交流信号完全无法送入第二级；\n"
            "   - 若用导线**短接** $C_2$，第一级高达 $U_{CQ1}\\approx 10.05\\,\\mathrm{V}$ 的直流集电极电位直接加至第二级基极（原仅 $2.84\\,\\mathrm{V}$），彻底破坏两级偏置，使 $T_2$ 深度饱和失效、输出失真归零。\n"
            "3. 若确需放大直流或极低频信号，必须改用专用直接耦合拓扑（如实验 3 差动放大级加电平移位电路）。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-T04",
        "chapterId": "lab2",
        "type": "解答题",
        "score": "8分",
        "isTeacherPicked": True,
        "teacherPickGroup": "written_hw",
        "teacherPickBadge": "教材P87思考题2",
        "sourceLabel": "实验2 课件思考题(2) · 教材 P87 第 2 题",
        "searchKeyword": "多级阻容耦合 优点 缺点 通频带 集成化",
        "stemMarkdown": (
            "**【教材 P87 思考题 2】** 为什么实际放大器常采用多级阻容耦合交流放大电路？它带来的主要优点和缺点分别是什么？"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **采用多级级联的原因**：微弱待测信号常为微伏至毫伏级，单级放大倍数有限（如实验 1 空载约 20 倍），多级级联使总增益呈几何乘积增长（$A_u=A_{u1}A_{u2}\\cdots A_{un}$，实验 2 两级空载达 $+101.5$ 倍）。\n"
            "2. **主要优点**：总电压放大倍数高；各级直流静态工作点相互独立、调试互不牵扯；可按功能分区优化（前级低电流高阻低噪、末级中点大摆幅强驱动）。\n"
            "3. **主要缺点**：通频带随级数增加而变窄（下限截止频率 $f_L$ 升高、上限截止频率 $f_H$ 降低）；存在级间加载损耗（后级输入电阻拉低前级交流负载），且前级噪声与非线性失真会被后级逐级放大；无法放大直流与极低频信号，大容量电解耦合电容难以在集成电路硅片内制造。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-T05",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验2 课堂录音 · 第 0004 段",
        "searchKeyword": "AC耦合 直流耦合 Uo1 2.84V 顶出屏幕",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 2 用示波器测量第一级输出 $U_{o1}$（C 点 / 第二级基极 $B_2$）与总输出 $U_o$ 时，为什么 CH1 和 CH2 必须全部设为交流耦合（AC）？若用直流耦合会怎样？"
        ),
        "options": [
            {"key": "A", "text": "$U_{o1}$ 叠加在约 $2.84\\,\\mathrm{V}$ 直流基底上而交流仅约 $190\\,\\mathrm{mV_{pp}}$；直流耦合下调小档位看交流会把波形顶出屏幕，调大档位看直流又会把交流压成直线"},
            {"key": "B", "text": "因为示波器直流耦合模式无法测量 $1\\,\\mathrm{kHz}$ 正弦波"},
            {"key": "C", "text": "直流耦合会把实验板的 $+12\\,\\mathrm{V}$ 电源直接短路到地"},
            {"key": "D", "text": "交流耦合能把两级反相波形自动翻转成同相"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "AC 耦合通过示波器内部隔直电容滤除约 $2.84\\,\\mathrm{V}$ 的静态基极直流电位，使 $190\\,\\mathrm{mV_{pp}}$ 纯交流波形围绕屏幕零线居中清晰展开；两通道均设 AC 耦合还能防止换接通道时波形突然消失在屏幕外。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L2-T06",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验2 课堂录音 · 第 0001–0002 段",
        "searchKeyword": "分段旁路 200Ω 130Ω 全部短路 温度漂移",
        "stemMarkdown": (
            "**【老师课堂提问】** 为什么实验 2 每级发射极把大电阻（$1.6\\,\\mathrm{k}\\Omega / 1.0\\,\\mathrm{k}\\Omega$）用 $100\\,\\mu\\mathrm{F}$ 电容旁路掉，却不把发射极电阻全部短路而仍保留 $200\\,\\Omega$ 与 $130\\,\\Omega$ 未旁路？"
        ),
        "options": [
            {"key": "A", "text": "全部不旁路会令增益过低，全部短路虽增益很高但强烈随晶体管 $\\beta$ 和温度漂移且极易过驱失真；分段保留小电阻引入适度局部负反馈，兼顾较高增益与稳定度"},
            {"key": "B", "text": "因为实验板上没有足够大的电解电容去旁路全部发射极电阻"},
            {"key": "C", "text": "保留 $200\\,\\Omega$ 与 $130\\,\\Omega$ 是为了限制输出短路时的直流电流"},
            {"key": "D", "text": "全部旁路会使第一级输出与输入变为同相"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "分段发射极电阻体现了经典的直流/交流解耦设计：直流通路用大阻值（$1.8\\,\\mathrm{k}\\Omega / 1.13\\,\\mathrm{k}\\Omega$）稳定 $Q$ 点；交流通路仅留 $200\\,\\Omega / 130\\,\\Omega$ 引入适度局部电流串联负反馈，实验 2 六项动态指标硬件与仿真偏差全部收紧在 $4\\%$ 以内即得益于此。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L2-T07",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验2 课堂录音 · 第 0002 & 0007 段",
        "searchKeyword": "Cf Rf 跨级负反馈 断开 1.6Vpp 合格线",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 2 开环测试时，板底跨级虚线支路（$C_f=10\\,\\mu\\mathrm{F}, R_f=2\\,\\mathrm{k}\\Omega$）若误接会出现什么现象？实验 2 空载总输出的课堂最低合格线是多少？"
        ),
        "options": [
            {"key": "A", "text": "误接会引入跨级深度负反馈使总增益从约 $100$ 倍骤降至约 $9\\sim 10$ 倍；空载总输出峰峰值须大于 $1.6\\,\\mathrm{V_{pp}}$（实测 $2.600\\,\\mathrm{V_{pp}}$ 达标）"},
            {"key": "B", "text": "误接会使总增益翻倍至 $200$ 倍；空载合格线为 $0.5\\,\\mathrm{V_{pp}}$"},
            {"key": "C", "text": "误接会破坏静态工作点导致两管饱和；空载合格线为 $5.0\\,\\mathrm{V_{pp}}$"},
            {"key": "D", "text": "误接对实验 2 无任何影响；空载合格线为 $1.0\\,\\mathrm{V_{pp}}$"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "板底 $C_f/R_f$ 是供实验 4 使用的跨级电压串联负反馈支路；实验 2 必须断开以测试开环两级性能，若空载总输出低于 $1.6\\,\\mathrm{V_{pp}}$ 应第一时间检查是否误接该支路或旁路电容接触不良。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L2-T08",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验2 课堂录音 · 第 0003 段",
        "searchKeyword": "双通道示波器 ui uo1 uo 相位关系 CH1 基准",
        "stemMarkdown": (
            "**【老师课堂提问】** 仅用双通道示波器，如何完整测出并证明 $u_i$、$u_{o1}$、$u_o$ 三个节点电压的幅值与相对相位关系？"
        ),
        "options": [
            {"key": "A", "text": "CH1 固定接输入 $u_i$ 作为共同相位基准与触发源，CH2 先测 $u_{o1}$ 观察反相 $180^\\circ$，再移至 $u_o$ 观察同相 $0^\\circ$，空载与带载共拍 4 张双通道图"},
            {"key": "B", "text": "CH1 接 $u_{o1}$、CH2 接 $u_o$ 拍一张即可，输入幅值直接抄信号发生器屏幕"},
            {"key": "C", "text": "把 $u_{o1}$ 与 $u_o$ 用导线并接在 CH2 上同时观测"},
            {"key": "D", "text": "用万用表交流电压挡分别测三个点的有效值即可确定相位"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "保持 CH1 固定监看输入 $u_i$ 既能锁定稳定触发源，又为 $u_{o1}$（反相）与 $u_o$（二次反相即同相）提供统一相位基准，同时实测每次工况下的板端实际输入幅值。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L2-T09",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "isTeacherPicked": True,
        "teacherPickGroup": "class_exam",
        "teacherPickBadge": "老师课堂口述提问",
        "sourceLabel": "实验2 课堂录音 · 第 0003 段",
        "searchKeyword": "实验箱电源 11.2V 校准 12.02V 0V直流偏置",
        "stemMarkdown": (
            "**【老师课堂提问】** 实验 2 老师要求弃用常偏低至 $11.2\\sim 11.6\\,\\mathrm{V}$ 的实验箱自带电源，改用双通道稳压电源校准至 $12\\,\\mathrm{V}$（实测 $12.02\\,\\mathrm{V}$）。若供电电压偏低会直接造成什么影响？"
        ),
        "options": [
            {"key": "A", "text": "两级静态工作点整体偏低、$I_{EQ}$ 减小，导致 $r_{be}$ 增大、电压增益下降且动态摆幅缩小"},
            {"key": "B", "text": "两级输出由同相变为反相"},
            {"key": "C", "text": "耦合电容 $C_2$ 的容抗减小一半"},
            {"key": "D", "text": "使两级静态电流 $I_{CQ1},I_{CQ2}$ 显著升高进入饱和"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "分压偏置中基极电位与电源电压成正比，电源偏低会降低两级静态电流 $I_{EQ}$，使发射结动态电阻 $r_e=U_T/I_{EQ}$ 偏大，从而拉低增益并压缩集电极摆幅空间。"
        ),
        "pptPage": 1,
    },

    # ---------- Lab 2: Report-Writing Decomposed Questions ----------
    {
        "id": "L2-R01",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §3.2 · 级间加载计算",
        "searchKeyword": "级间加载 Ri2 8.66kΩ R'L1 1.754kΩ",
        "stemMarkdown": (
            "在实验 2 中频小信号模型中，已知 $R_{c1}=2.2\\,\\mathrm{k}\\Omega$，第二级输入电阻 $R_{i2}=R_{b3}\\parallel R_{b4}\\parallel[r_{be2}+(1+\\beta_2)R_{e2}]\\approx 8.66\\,\\mathrm{k}\\Omega$。"
            "第一级的实际交流等效负载电阻 $R'_{L1}$ 约为多少？"
        ),
        "options": [
            {"key": "A", "text": "$1.754\\,\\mathrm{k}\\Omega$（即 $R_{c1}\\parallel R_{i2}$）"},
            {"key": "B", "text": "$2.200\\,\\mathrm{k}\\Omega$（仅取 $R_{c1}$，忽略后级）"},
            {"key": "C", "text": "$10.86\\,\\mathrm{k}\\Omega$（$R_{c1}+R_{i2}$）"},
            {"key": "D", "text": "$0.947\\,\\mathrm{k}\\Omega$（$R_{c2}\\parallel R_L$）"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "第二级输入电阻 $R_{i2}=8.66\\,\\mathrm{k}\\Omega$ 经耦合电容 $C_2$ 并联于第一级集电极电阻 $R_{c1}=2.2\\,\\mathrm{k}\\Omega$ 两端，因此 $R'_{L1}=2.2\\parallel 8.66=1.754\\,\\mathrm{k}\\Omega$，使第一级理论增益由无级间加载时的 $-9.6$ 变为 $-7.66$（仿真 $-7.634$，实测 $-7.344$）。"
        ),
        "pptPage": 3,
    },
    {
        "id": "L2-R02",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §5.2 & §6.3 · 带载效应与反推 Ro",
        "searchKeyword": "带载 1.8kΩ 101.523 49.276 反推 Ro 1.908kΩ",
        "relatedProblemId": "prob-lab2-coupling",
        "stemMarkdown": (
            "实验 2 硬件实测空载总增益 $A_{u,\\mathrm{NL}}=+101.523$，接入现场实测负载 $R_L=1.8\\,\\mathrm{k}\\Omega$ 后总增益变为 $A_{u,\\mathrm{L}}=+49.276$（而第一级 $|A_{u1}|$ 保持 $7.34\\sim 7.45$ 基本不变）。"
            "据此间接反推的末级输出电阻 $R_o$ 约为多少？\n\n"
            "![实验2 带载1.8kΩ仿真波形](materials/sim-figures/lab2/Lab2_03_Loaded_1p8k_osc.png)"
        ),
        "options": [
            {"key": "A", "text": "$1.908\\,\\mathrm{k}\\Omega$，与末级集电极电阻 $R_{c2}=2.0\\,\\mathrm{k}\\Omega$ 吻合"},
            {"key": "B", "text": "$3.708\\,\\mathrm{k}\\Omega$，等于两级集电极电阻之和"},
            {"key": "C", "text": "$0.947\\,\\mathrm{k}\\Omega$，等于 $R_{c2}\\parallel R_L$"},
            {"key": "D", "text": "$146\\,\\Omega$，呈现深度负反馈低输出电阻"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "$$R_o\\approx R_L\\left(\\frac{|A_{u,\\mathrm{NL}}|}{|A_{u,\\mathrm{L}}|}-1\\right)=1.8\\times\\left(\\frac{101.523}{49.276}-1\\right)=1.908\\,\\mathrm{k}\\Omega$$\n"
            "与仿真反推值 $1.986\\,\\mathrm{k}\\Omega$ 及理论 $R_{c2}=2.0\\,\\mathrm{k}\\Omega$ 高度吻合；同时验证了外接负载仅影响末级而不影响第一级增益。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-R03",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §3.1 · 端口与真实负载记录",
        "searchKeyword": "A端 B端 C端 D端 RL 1.8kΩ 2.0kΩ",
        "stemMarkdown": (
            "关于实验 2 电路板端口定义与外接负载核实记录，以下哪一项准确无误？"
        ),
        "options": [
            {"key": "A", "text": "A 端为直接输入 $U_i$，C 端为级间输出 $U_{o1}$（$B_2$ 处），D 端为总输出 $U_o$；现场实接负载为 $1.8\\,\\mathrm{k}\\Omega$，报告主分析按 $1.8\\,\\mathrm{k}\\Omega$ 并附 $2.0\\,\\mathrm{k}\\Omega$ 仿真对照"},
            {"key": "B", "text": "C 端为总输出端，D 端为跨级负反馈接地端；必须把实测负载强行改写成 $2.0\\,\\mathrm{k}\\Omega$"},
            {"key": "C", "text": "测静态工作点时接入或断开 $R_L$ 会大幅改变第二级 $U_{CQ2}$"},
            {"key": "D", "text": "两只 2N2222A 在上电前总共只需用二极管挡测 4 次"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "输出耦合电容 $C_3$ 隔直故接断 $R_L$ 不影响 6 个静态电位；两只晶体管共 4 个 PN 结正反需测 **8 次**（实测正向 $0.724\\sim 0.727\\,\\mathrm{V}$，反向全部 OL）；报告如实按实接 $1.8\\,\\mathrm{k}\\Omega$ 对比仿真，并另建 `Lab2_03b_Loaded_2p0k_Ref.ms14` 对照课件 $2.0\\,\\mathrm{k}\\Omega$。"
        ),
        "pptPage": 2,
    },
    {
        "id": "L2-R04",
        "chapterId": "lab2",
        "type": "选择题",
        "score": "2分",
        "sourceLabel": "实验2 报告 §7 · 1.5 倍改进为何要出示极值",
        "searchKeyword": "最大值 最小值 峰峰值 单侧削波 对称性",
        "stemMarkdown": (
            "**【老师课堂判分要点】** 在实验 2 将增益提高 $1.5$ 倍的仿真验证中，为什么老师反复要求示波器读数必须给出**最大值与最小值**，不能只给峰峰值 $U_{o,\\mathrm{pp}}$？"
        ),
        "options": [
            {"key": "A", "text": "仅看峰峰值无法发现单侧轻微削顶或削底失真；同时给出 $U_{o,\\max}=+1.984\\,\\mathrm{V}$ 与 $U_{o,\\min}=-2.056\\,\\mathrm{V}$ 才能定量证实正负半周高度对称无失真"},
            {"key": "B", "text": "因为 Multisim 示波器不能计算两游标之间的峰峰值差"},
            {"key": "C", "text": "为了用最大值与最小值之和除以 2 去计算静态集电极电位 $U_{CQ2}$"},
            {"key": "D", "text": "因为交流正弦波的最大值一定等于峰峰值"},
        ],
        "answerKeys": ["A"],
        "answerMarkdown": (
            "**答案：A**\n\n"
            "若增益提升后波形正半周或负半周已轻度碰顶/碰底，总峰峰值仍可能凑近 $1.5$ 倍而肉眼不易察觉；只有直接读出正负峰值并检验 $|U_{o,\\max}|\\approx |U_{o,\\min}|$（差仅 $3.5\\%$），才能确证放大器全程处于线性无失真区。"
        ),
        "pptPage": 4,
    },
    {
        "id": "L2-R05",
        "chapterId": "lab2",
        "type": "解答题",
        "score": "8分",
        "sourceLabel": "实验2 报告 §6.2 & §6.3 · 数据处理 ② ③",
        "searchKeyword": "实验2 实测 仿真 误差对比 带载变化 解释",
        "stemMarkdown": (
            "**【课件数据处理 ② & ③】** 汇总实验 2 空载与带载 $1.8\\,\\mathrm{k}\\Omega$ 下 $A_{u1}$、$A_{u2}$、$A_u$ 的硬件实测与 Multisim 仿真对比数据，"
            "说明为何全部六项偏差均小于 $4\\%$，并解释带载后各级增益的变化规律。"
        ),
        "options": [],
        "answerMarkdown": (
            "1. **三方核心数据**：\n"
            "   - **空载**：$|A_{u1}|$ 实测 $7.344$ vs 仿真 $7.634$（$-3.80\\%$）；$|A_{u2}|$ 实测 $13.830$ vs 仿真 $13.778$（$+0.38\\%$）；$|A_u|$ 实测 $101.523$ vs 仿真 $105.175$（$-3.47\\%$），输出与输入同相。\n"
            "   - **带载 $1.8\\,\\mathrm{k}\\Omega$**：$|A_{u1}|$ 实测 $7.447$ vs 仿真 $7.641$（$-2.54\\%$）；$|A_{u2}|$ 实测 $6.614$ vs 仿真 $6.545$（$+1.05\\%$）；$|A_u|$ 实测 $49.276$ vs 仿真 $50.008$（$-1.46\\%$）。\n"
            "2. **误差高度收敛原因**：两级均保留未旁路射极电阻（$200\\,\\Omega / 130\\,\\Omega$）形成局部负反馈，显著抑制了晶体管 $\\beta$ 离散性；且电源校准至 $12.02\\,\\mathrm{V}$ 与仿真严格同步，残余 $<4\\%$ 偏差来自电阻公差与示波器分辨率。\n"
            "3. **带载规律解释**：耦合电容与晶体管单向传输使两级隔离，$R_L=1.8\\,\\mathrm{k}\\Omega$ 仅与末级 $R_{c2}=2.0\\,\\mathrm{k}\\Omega$ 并联得 $R'_{L2}=0.947\\,\\mathrm{k}\\Omega$，因此 $A_{u1}$ 几乎不变，而 $A_{u2}$ 与总增益 $A_u$ 同步下降 $51.46\\%$（仿真 $52.45\\%$）。"
        ),
        "pptPage": 4,
    },
]
