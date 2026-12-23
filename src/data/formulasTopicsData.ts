export type FormulaCategoryId = 'structure' | 'operation' | 'algorithm';
export type TopicGroupId = 'linear' | 'tree' | 'graph';

export interface FormulaItem {
  id: string;
  category: FormulaCategoryId;
  chapterLabel: string;
  name: string;
  formulaLatex: string;
  explanation: string;
  pitfall: string;
  corpusId: string;
  problemId?: string;
}

export interface CodeBlankPiece {
  code?: string;
  blank?: {
    id: string;
    label: string;
    answer: string;
    explain: string;
  };
}

export interface CodeBlankExercise {
  id: string;
  title: string;
  lang?: string;
  caption: string;
  pieces: CodeBlankPiece[];
}

export interface TopicComparisonTable {
  title: string;
  headers: string[];
  rows: string[][];
}

export interface SpecialTopic {
  id: string;
  num: number;
  group: TopicGroupId;
  groupLabel: string;
  examWeight: string;
  title: string;
  shortTitle: string;
  subtitle: string;
  keyTakeaways: Array<{ label: string; body: string }>;
  tables?: TopicComparisonTable[];
  codeBlanks?: CodeBlankExercise[];
  pitfalls: string[];
  textbookCorpusIds: string[];
  pptRef?: { docFile: string; slideNum: number; label: string };
  relatedProblemIds: string[];
  drillRule: {
    label: string;
    chapters: string[];
    pattern: string;
    maxCount: number;
  };
}

export const FORMULA_CATEGORY_META: Array<{
  id: FormulaCategoryId;
  title: string;
  subtitle: string;
}> = [
  {
    id: 'structure',
    title: '一、静态偏置、小信号与单双级增益公式',
    subtitle: '分压偏置 Q 点、微变等效 r_e/r_be、共射单级增益、不失真摆幅与两级级间加载',
  },
  {
    id: 'operation',
    title: '二、差动放大、负反馈与运放变换公式',
    subtitle: '差模/共模/CMRR、电压串联负载效应修正、电流串联浮地模型、运放同相求和与实用反相积分',
  },
  {
    id: 'algorithm',
    title: '三、仪器实测、阻抗反推与误差归一化公式',
    subtitle: '串联电阻法测 Ri、归一化增益法测 Ro、50Ω 信号源分压、容抗估算与 256 次平均降噪',
  },
];

export const ALL_FORMULAS: FormulaItem[] = [
  // ==================== 1. 静态偏置与单双级放大 ====================
  {
    id: 'f-lab1-qpoint',
    category: 'structure',
    chapterLabel: '实验1 · 共射单管',
    name: '静态工作点电位差与支路电流计算',
    formulaLatex: '$$U_{BEQ}=U_{BQ}-U_{EQ},\\quad U_{CEQ}=U_{CQ}-U_{EQ},\\quad I_{EQ}=\\frac{U_{EQ}}{R_{e1}+R_{e2}},\\quad I_{CQ}\\approx\\frac{V_{CC}-U_{CQ}}{R_c}$$',
    explanation: '由万用表 20 V 直流挡测得三极对地电位直接导出极间电压与工作电流，验证放大区判据 $U_{CQ}>U_{BQ}>U_{EQ}$ 且 $U_{BEQ}\\approx 0.6\\sim 0.7\\,\\mathrm{V}$。',
    pitfall: '用电阻给定值分别计算 $I_{CQ}$ 与 $I_{EQ}$ 时，电阻公差与供电微偏可能令表观 $I_{CQ}$ 略大于 $I_{EQ}$，这是公差引起，不可误判为负基极电流。',
    corpusId: 'rep-lab1-001',
    problemId: 'prob-lab1-qpoint',
  },
  {
    id: 'f-lab1-thevenin',
    category: 'structure',
    chapterLabel: '实验1 · 分压偏置',
    name: '基极分压偏置戴维南等效',
    formulaLatex: '$$V_{\\mathrm{TH}}=V_{CC}\\frac{R_{b2}}{R_{b1}+R_{b2}}=2.44\\,\\mathrm{V},\\quad R_b=R_{b1}\\parallel R_{b2}=9.56\\,\\mathrm{k}\\Omega$$',
    explanation: '实验 1 取 $R_{b1}=47\\,\\mathrm{k}\\Omega$、$R_{b2}=12\\,\\mathrm{k}\\Omega$、$V_{CC}=12\\,\\mathrm{V}$；空载分压 $2.44\\,\\mathrm{V}$，接入基极电流 $I_{BQ}$ 加载后实际 $U_{BQ}$ 略低，实测 $2.21\\,\\mathrm{V}$、仿真 $2.372\\,\\mathrm{V}$。',
    pitfall: '断开 $C_E$ 提高输入电阻时，$R_i$ 的绝对天花板正是偏置并联电阻 $R_b=9.56\\,\\mathrm{k}\\Omega$，不会无限增大。',
    corpusId: 'rep-lab1-002',
    problemId: 'prob-lab1-qpoint',
  },
  {
    id: 'f-lab1-re-rbe',
    category: 'structure',
    chapterLabel: '实验1 · 小信号模型',
    name: '发射结动态电阻与输入电阻',
    formulaLatex: '$$r_e=\\frac{U_T}{I_{EQ}}\\approx\\frac{26\\,\\mathrm{mV}}{I_{EQ}},\\qquad r_{be}=r_{bb\'}+(1+\\beta)r_e$$',
    explanation: '在实验 1 仿真工作点 $I_{EQ}=1.576\\,\\mathrm{mA},\\beta=220$ 下得 $r_e=16.50\\,\\Omega,r_{be}\\approx 3.85\\,\\mathrm{k}\\Omega$；抬高静态电流会减小 $r_e$ 与 $r_{be}$，增强放大能力。',
    pitfall: '即使处于全程导通区无截止失真，静态工作点仍通过 $r_e=U_T/I_{EQ}$ 直接影响动态增益与线性度。',
    corpusId: 'rep-lab1-004',
    problemId: 'prob-lab1-ce-proof',
  },
  {
    id: 'f-lab1-au-ce',
    category: 'structure',
    chapterLabel: '实验1 · 旁路效应',
    name: '含未旁路射极电阻的共射电压增益',
    formulaLatex: '$$A_u\\approx -\\frac{\\beta R\'_L}{r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}}\\approx -\\frac{R\'_L}{r_e+R_{E,\\mathrm{ac}}}$$',
    explanation: '接入 $C_E$ 时 $R_{E,\\mathrm{ac}}=R_{e1}=100\\,\\Omega$，空载理论 $-20.60$；断开 $C_E$ 时 $R_{E,\\mathrm{ac}}=R_{e1}+R_{e2}=1.1\\,\\mathrm{k}\\Omega$，空载骤降至 $-2.150$，且增益对 $\\beta$ 离散性不再敏感。',
    pitfall: '报告中写带载增益时，须明确 $R\'_L=R_c\\parallel R_L$；共射电路单级反相，增益必须保留负号。',
    corpusId: 'rep-lab1-005',
    problemId: 'prob-lab1-ce-proof',
  },
  {
    id: 'f-lab1-ri-ro-model',
    category: 'structure',
    chapterLabel: '实验1 · 三大指标证明',
    name: '共射电路输入电阻与计入 Early 效应的输出电阻',
    formulaLatex: '$$R_i=R_{b1}\\parallel R_{b2}\\parallel[r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}],\\qquad R_o=R_c\\parallel\\left[r_{ce}\\left(1+\\frac{\\beta R_{E,\\mathrm{ac}}}{r_{be}+R_{E,\\mathrm{ac}}+R_b\\parallel R_s}\\right)+R_{E,\\mathrm{ac}}\\right]$$',
    explanation: '断开 $C_E$ 使基极看入阻抗从 $25.95\\,\\mathrm{k}\\Omega$ 升至 $246.95\\,\\mathrm{k}\\Omega$，$R_i$ 仿真由 $6.943\\,\\mathrm{k}\\Omega$ 增至 $9.189\\,\\mathrm{k}\\Omega$（$+32.3\\%$）；$R_{o,\\mathrm{BJT}}\\gg R_c$，故 $R_o$ 仅从 $2.388\\,\\mathrm{k}\\Omega$ 微增至 $2.398\\,\\mathrm{k}\\Omega$（$+0.4\\%$）。',
    pitfall: '证明 $C_E$ 对 $R_o$ 的影响时，不能只写理想 $R_o=R_c$，应计入 $r_{ce}=V_{AF}/I_{CQ}$ 给出微增的严密解析依据。',
    corpusId: 'rep-lab1-012',
    problemId: 'prob-lab1-ce-proof',
  },
  {
    id: 'f-lab1-swing',
    category: 'structure',
    chapterLabel: '实验1 · 失真判据',
    name: '最大不失真输出摆幅上限',
    formulaLatex: '$$\\widehat{U}_{o,\\max}\\le\\min\\{I_{CQ}R\'_L,\\; U_{CEQ}-U_{CE,\\mathrm{sat}}\\}$$',
    explanation: '受截止区 $I_{CQ}R\'_L$ 与饱和区 $U_{CEQ}-U_{CE,\\mathrm{sat}}$ 双向约束；$Q$ 点过高出现负半周底部削平（饱和失真），$Q$ 点过低出现正半周顶部削平（截止失真）。',
    pitfall: '共射电路输出与输入反相，因此饱和失真削的是输出波形的底部，截止失真削的是顶部，切勿与输入半周混淆。',
    corpusId: 'rep-lab1-015',
    problemId: 'prob-lab1-distortion',
  },
  {
    id: 'f-lab2-cascade',
    category: 'structure',
    chapterLabel: '实验2 · 两级级联',
    name: '两级阻容耦合增益乘积与级间加载',
    formulaLatex: '$$R_{i2}=R_{b3}\\parallel R_{b4}\\parallel[r_{be2}+(1+\\beta_2)R_{e2}]\\approx 8.66\\,\\mathrm{k}\\Omega,\\quad R\'_{L1}=R_{c1}\\parallel R_{i2}=1.754\\,\\mathrm{k}\\Omega,\\quad A_u=A_{u1}A_{u2}>0$$',
    explanation: '第一级与输入反相（实测 $A_{u1}=-7.344$），第二级再次反相（实测 $A_{u2}=-13.830$），总输出与输入同相（实测 $A_u=+101.523$）。',
    pitfall: '计算第一级交流负载时切勿漏掉第二级输入电阻 $R_{i2}$ 的并联加载作用，否则会高估 $A_{u1}$ 约 $25\\%$。',
    corpusId: 'rep-lab2-003',
    problemId: 'prob-lab2-coupling',
  },
  {
    id: 'f-lab2-1p5x',
    category: 'structure',
    chapterLabel: '实验2 · 1.5 倍改进',
    name: '板端合法 1.5 倍增益外接支路参数方程',
    formulaLatex: '$$\\frac{A\'_{u1}}{A_{u1}}\\approx\\frac{r\'_{e1}+R_{e1}}{r\'_{e1}+(R_{e1}\\parallel R_g)}=1.5\\implies R_{e1}\\parallel R_g=123.4\\,\\Omega,\\quad R_g\\approx 322\\,\\Omega\\text{（微调选 }316\\,\\Omega\\text{）}$$',
    explanation: '在板端可用插孔 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 间串接 $R_g=316\\,\\Omega$ 与 $C_g=100\\,\\mu\\mathrm{F}$：直流下 $C_g$ 开路保持两级 $Q$ 点五位小数不变，交流下 $R_g$ 与 $R_{e1}=200\\,\\Omega$ 并联，实得 $|A_u|=157.972$（$1.502\\times$）。',
    pitfall: '实验板 $R_{e1}$ 与 $R\'_{e1}$ 之间无引出插孔，不可直接跨接 $R_{e1}$ 两端，只能从 $\\mathrm{E}_1$ 接至 $\\mathrm{GND}$。',
    corpusId: 'rep-lab2-014',
    problemId: 'prob-lab2-1p5x',
  },

  // ==================== 2. 差动、负反馈与运放变换 ====================
  {
    id: 'f-lab3-diff-gain',
    category: 'operation',
    chapterLabel: '实验3 · 差动放大',
    name: '差动放大电路理想对称差模增益与单双端关系',
    formulaLatex: '$$A_{ud}=-\\frac{\\beta R_c}{r_{be}+(1+\\beta)\\frac{R_p}{2}},\\qquad A_{ud1}=\\frac{A_{ud}}{2},\\qquad A_{ud2}=-\\frac{A_{ud}}{2}$$',
    explanation: '差模激励下两管射极公共点为交流虚地，故 $R_{e1}$ 尾与 $V_3$ 恒流源尾的差模增益几乎相等（实测 $-32.60$ 与 $-32.78$）；双端输出差模增益严格等于单端输出的 2 倍。',
    pitfall: '扣除各自尾部零输入基线后再算直流差模增益：$A_{d,\\text{双}}=[U_{od}-U_{od}(0)]/(U_{i1}-U_{i2})$。',
    corpusId: 'rep-lab3-002',
    problemId: 'prob-lab3-cmrr',
  },
  {
    id: 'f-lab3-cmrr',
    category: 'operation',
    chapterLabel: '实验3 · 共模抑制比',
    name: '中心差分共模增益与共模抑制比 CMRR',
    formulaLatex: '$$A_c^{\\pm}=\\frac{U_{\\text{out}}(+0.1)-U_{\\text{out}}(-0.1)}{0.2},\\qquad \\mathrm{CMRR}=\\left|\\frac{A_d}{A_c}\\right|,\\qquad \\mathrm{CMRR}_{\\mathrm{dB}}=20\\log_{10}(\\mathrm{CMRR})$$',
    explanation: '正负 $\\pm 0.1\\,\\mathrm{V}$ 中心差分可消去 $1\\%$ 电阻失配引起的约 $55\\,\\mathrm{mV}$ 静态零偏；仿真中 $V_3$ 恒流源尾单端 CMRR 达 $11689$（$81.36\\,\\mathrm{dB}$），较 $R_{e1}$ 尾（$33.2 / 30.42\\,\\mathrm{dB}$）提升 $350$ 倍。',
    pitfall: '测试纯共模时必须使用单台直流源一拖二同时接两个输入端，避免两台独立源的毫伏差异被差模放大淹没共模读数。',
    corpusId: 'rep-lab3-004',
    problemId: 'prob-lab3-cmrr',
  },
  {
    id: 'f-lab3-single-cm',
    category: 'operation',
    chapterLabel: '实验3 · 单端共模抑制',
    name: '单端输出共模增益与尾部动态内阻',
    formulaLatex: '$$A_{uc1}=A_{uc2}\\approx -\\frac{R_c}{2R_{\\mathrm{tail}}+r_e},\\qquad r_{\\mathrm{tail}}=\\frac{\\Delta v_{\\mathrm{tail}}}{\\Delta i_{\\mathrm{tail}}}$$',
    explanation: '即使仅取单端 $C_1$ 对地输出，公共射极尾阻仍构成共模负反馈；$R_{e1}=10\\,\\mathrm{k}\\Omega$ 时单端 $A_c\\approx -0.50$（仿真 $-0.4903$），$V_3$ 恒流源动态内阻极大从而将单端 $A_c$ 压至 $-0.0014$。',
    pitfall: '恒流源 $V_3$ 只有在放大区才呈现高动态内阻，进入饱和区时恒流特性失效。',
    corpusId: 'rep-lab3-003',
    problemId: 'prob-lab3-cmrr',
  },
  {
    id: 'f-lab4-vsfb',
    category: 'operation',
    chapterLabel: '实验4 · 电压串联负反馈',
    name: '跨级电压串联反馈系数与基本闭环公式',
    formulaLatex: '$$F_{uu}=\\left.\\frac{u_f}{u_o}\\right|_{i_{e1}=0}\\approx\\frac{R_{e1}}{R_f+R_{e1}}=\\frac{200}{2200}=0.09091,\\quad A_{uf}=\\frac{A_u}{1+A_u F_{uu}},\\quad R_{of}=\\frac{R_o}{1+A_u F_{uu}}$$',
    explanation: '硬件实测加入负反馈后空载增益由 $99.412$ 降至 $9.204$，输出电阻由 $1886.8\\,\\Omega$ 降至 $146.1\\,\\Omega$（降幅 $92.25\\%$），带 $1993\\,\\Omega$ 负载保持率由 $51.37\\%$ 跃升至 $93.17\\%$。',
    pitfall: '实验板与报告册中 $R_f=2\\,\\mathrm{k}\\Omega$，旧教材曾印作 $10\\,\\mathrm{k}\\Omega$，计算必须以实际板载 $2\\,\\mathrm{k}\\Omega$ 为准。',
    corpusId: 'rep-lab4-002',
    problemId: 'prob-lab4-vsfb',
  },
  {
    id: 'f-lab4-loading',
    category: 'operation',
    chapterLabel: '实验4 · 反馈负载效应',
    name: '计入 2.2 kΩ 反馈网络负载效应的精确修正',
    formulaLatex: '$$A\'_u=A_u\\frac{R_f+R_{e1}}{R_f+R_{e1}+R_o},\\quad R\'_o=R_o\\parallel(R_f+R_{e1}),\\quad A_{uf}=\\frac{A\'_u}{1+A\'_u F_{uu}}$$',
    explanation: '由于 $R_f+R_{e1}=2.2\\,\\mathrm{k}\\Omega$ 与末级开环输出电阻 $R_o\\approx 1.89\\,\\mathrm{k}\\Omega$ 同量级，忽略其分流会高估闭环增益 $+7.6\\%$；修正得 $A\'_u=53.51$、$A_{uf}=9.124$，与实测 $9.204$ 仅差 $-0.87\\%$。',
    pitfall: '反馈支路不仅采样信号，还并联在输出端消耗功率；当反馈支路阻值不远大于 $R_o$ 时必须做拆环负载修正。',
    corpusId: 'rep-lab4-010',
    problemId: 'prob-lab4-loading',
  },
  {
    id: 'f-lab4-csfb',
    category: 'operation',
    chapterLabel: '实验4 · 电流串联拓展',
    name: '纯分立电流串联负反馈跨导与浮地输出方程',
    formulaLatex: '$$u_f=(i_L+i_{e1})R_{e1},\\quad A_{gf}=\\frac{A_g}{1+A_g R_{e1}},\\quad A_{uf}=\\frac{u_L}{u_i}=\\frac{A_g R_L}{1+A_g R_{e1}},\\quad u_L=u_D-u_{\\mathrm{FB}}$$',
    explanation: '深度负反馈且 $i_{e1}\\ll i_L$ 时才近似 $|A_{uf}|\\approx R_L/R_{e1}$；将 $C_{e2}$ 上移全旁路 $\\mathrm{E}_2$ 重建深度负反馈并取 $R_{e1}=970\\,\\Omega$，实得 $|A_{uf}|=2.0024$，闭环输出电阻达 $171.1\\,\\mathrm{k}\\Omega$。',
    pitfall: '浮地负载 $R_L$ 下端 $\\mathrm{FB}$ 电位约等于 $u_i$，单端接地测 D 点会误得 $u_D=u_L+u_{\\mathrm{FB}}\\approx 3u_i$，必须差分跨测 $u_L=u_D-u_{\\mathrm{FB}}$。',
    corpusId: 'rep-lab4-014',
    problemId: 'prob-lab4-csfb',
  },
  {
    id: 'f-lab5-stage1',
    category: 'operation',
    chapterLabel: '实验5 · 第一级限幅',
    name: '双向串联稳压管限幅电平与限流电阻电流',
    formulaLatex: '$$u_{o1}=\\pm(U_Z+U_F)\\approx\\pm(5.1+0.7)\\sim\\pm 6.0\\,\\mathrm{V},\\qquad I_Z\\approx\\frac{U_{\\mathrm{om}}-U_{o1}}{R_3}=\\frac{10-6}{510}\\approx 7.8\\,\\mathrm{mA}$$',
    explanation: '利用两只 `1N4733A` $5.1\\,\\mathrm{V}$ 单稳管反向串联，正负半周分别一管反向击穿、一管正向导通；$R_3=510\\,\\Omega$ 提供约 $7.8\\,\\mathrm{mA}$ 总电流，扣除后级负载后仍稳定在深击穿低动态电阻区。',
    pitfall: '若误取 $R_3=3.3\\,\\mathrm{k}\\Omega$，供电电流仅 $1.2\\,\\mathrm{mA}$，被第三级输入电流抽干后稳压失效，导致三路波形同时畸变。',
    corpusId: 'rep-lab5-008',
    problemId: 'prob-lab5-arch',
  },
  {
    id: 'f-lab5-stage2',
    category: 'operation',
    chapterLabel: '实验5 · 第二级搬移',
    name: '同相求和直流电平搬移精确传输式',
    formulaLatex: '$$u_+=\\frac{R_5}{R_4+R_5}u_{o1}+\\frac{R_4}{R_4+R_5}(+12)=\\frac{2}{3}u_{o1}+4.0\\,\\mathrm{V},\\qquad u_{o2}=\\left(1+\\frac{R_7}{R_6}\\right)u_+=\\frac{5}{6}u_{o1}+5.0\\,\\mathrm{V}$$',
    explanation: '取 $R_4=20\\,\\mathrm{k}\\Omega, R_5=40\\,\\mathrm{k}\\Omega, R_6=20\\,\\mathrm{k}\\Omega, R_7=5\\,\\mathrm{k}\\Omega$，将 $\\pm 6\\,\\mathrm{V}$ 双向方波无反相精准变换为 $0\\sim +10.0\\,\\mathrm{V}$ 单向方波，同时从 `UO1` 汲取电流仅约 $0.3\\,\\mathrm{mA}$。',
    pitfall: '在 $\\pm 12\\,\\mathrm{V}$ 供电下 `UA741CD` 正饱和输出上限恰约 $+10.0\\,\\mathrm{V}$，设计目标恰好落在不削顶边缘，切勿调低供电轨。',
    corpusId: 'rep-lab5-011',
    problemId: 'prob-lab5-arch',
  },
  {
    id: 'f-lab5-stage3',
    category: 'operation',
    chapterLabel: '实验5 · 第三级积分',
    name: '实用反相积分器电阻选型与反相偏置搬移',
    formulaLatex: '$$R_8=\\frac{U_{o1}R_{10}}{U_{\\mathrm{mid,pk}}}\\tanh\\!\\left(\\frac{T}{4R_{10}C_1}\\right)\\approx 5.00\\,\\mathrm{k}\\Omega,\\qquad u_{o3}=-\\left(\\frac{R_{13}}{R_{11}}u_{\\mathrm{mid}}+\\frac{R_{13}}{R_{12}}(-12)\\right)=-u_{\\mathrm{mid}}+3.0\\,\\mathrm{V}$$',
    explanation: '$C_1=100\\,\\mathrm{nF}$ 并联 $R_{10}=51\\,\\mathrm{k}\\Omega$ 得 $\\tau_{\\mathrm{DC}}=5.1\\,\\mathrm{ms}=10.2(T/2)$，线性度偏差仅 $0.08\\%$ 且防止偏置电流饱和；级联时微调 $R_8=4.8\\,\\mathrm{k}\\Omega,R_{12}=41\\,\\mathrm{k}\\Omega$ 补偿运放压摆率与饱和恢复不对称。',
    pitfall: '绝不能把含 $+5\\,\\mathrm{V}$ 直流均值的单向方波 `UO2` 直接送入积分器，否则积分电容会迅速充至电源轨饱和。',
    corpusId: 'rep-lab5-013',
    problemId: 'prob-lab5-load',
  },

  // ==================== 3. 仪器实测与误差分析公式 ====================
  {
    id: 'f-gen-ri',
    category: 'algorithm',
    chapterLabel: '仪器实测 · 阻抗法',
    name: '串联已知电阻分压法测交流输入电阻',
    formulaLatex: '$$R_i=R_s\\frac{U_{i,\\mathrm{pp}}}{U_{s,\\mathrm{pp}}-U_{i,\\mathrm{pp}}}$$',
    explanation: '信号从 B 端经已知电阻 $R_s$ 接入，CH1 测源端 $U_s$、CH2 测放大器输入端 $U_i$；必须选与 $R_i$ 同量级的 $R_s$（如 $5.1\\,\\mathrm{k}\\Omega$），使分母 $U_s-U_i$ 足够大以抑制噪声误差。',
    pitfall: '输入端有隔直耦合电容 $C_1$，禁止直接用万用表直流欧姆挡测 $R_i$；测完须断电隔离实测 $R_s$ 阻值。',
    corpusId: 'rep-lab1-006',
    problemId: 'prob-lab1-ri-ro',
  },
  {
    id: 'f-gen-ro',
    category: 'algorithm',
    chapterLabel: '仪器实测 · 归一化法',
    name: '输出电阻直接压比法与输入归一化增益法',
    formulaLatex: '$$R_{o,\\text{直接}}=R_L\\left(\\frac{U_{o,\\mathrm{NL}}}{U_{o,\\mathrm{L}}}-1\\right),\\qquad R_{o,\\text{归一化}}=R_L\\left(\\frac{|A_{u,\\mathrm{NL}}|}{|A_{u,\\mathrm{L}}|}-1\\right)$$',
    explanation: '当空载与带载两次测试的板端输入幅值存在微小漂移（如实验 1 的 $85.6\\,\\mathrm{mV}$ 与 $82.4\\,\\mathrm{mV}$ 或实验 4 的 $20.40\\,\\mathrm{mV}$ 与 $20.17\\,\\mathrm{mV}$）时，输入归一化增益法能完全消除输入波动引入的系统误差。',
    pitfall: '测 $R_o$ 时须先断电隔离用万用表测出 $R_L$ 真实阻值（如实验 4 实测 $1993\\,\\Omega$），并保证中频段无明显相移。',
    corpusId: 'rep-lab4-004',
    problemId: 'prob-lab1-ri-ro',
  },
  {
    id: 'f-gen-afg-div',
    category: 'algorithm',
    chapterLabel: '仪器实测 · 信号源内阻',
    name: '函数信号发生器 50 Ω 内阻板端分压公式',
    formulaLatex: '$$U_{i1,\\mathrm{pp}}=U_{s,\\mathrm{pp}}\\cdot\\frac{R_{\\mathrm{in}}}{R_s+R_{\\mathrm{in}}}=150\\times\\frac{510}{50+510}=136.6\\,\\mathrm{mV_{pp}}$$',
    explanation: '实验 3 中 AFG1022 高阻挡设 $150\\,\\mathrm{mV_{pp}}$，其 $50\\,\\Omega$ 内阻与差动板基极 $R_{b1}=510\\,\\Omega$ 分压，板端实得 $136.2\\,\\mathrm{mV_{pp}}$（仿真 $136.41\\,\\mathrm{mV_{pp}}$），计算增益必须以示波器实测板端电压为准。',
    pitfall: '绝不能直接拿信号发生器屏幕设定值当作实际输入电压代入增益公式。',
    corpusId: 'rep-lab3-008',
    problemId: 'prob-lab3-ac',
  },
  {
    id: 'f-gen-xc',
    category: 'algorithm',
    chapterLabel: '仪器实测 · 容抗校验',
    name: '1 kHz 中频交流容抗检验公式',
    formulaLatex: '$$X_C=\\frac{1}{2\\pi f C}\\implies \\begin{cases}100\\,\\mu\\mathrm{F}\\to 1.59\\,\\Omega\\\\47\\,\\mu\\mathrm{F}\\to 3.39\\,\\Omega\\\\10\\,\\mu\\mathrm{F}\\to 15.9\\,\\Omega\\end{cases}\\quad (f=1\\,\\mathrm{kHz})$$',
    explanation: '用于定量证明旁路电容与耦合电容在中频是否近似交流短路：实验 1 中 $100\\,\\mu\\mathrm{F}$ 与旧课件 $47\\,\\mu\\mathrm{F}$ 容抗均远小于 $R_{e1}+r_e\\approx 116.5\\,\\Omega$，对增益影响不足 $1.5\\%$。',
    pitfall: '若电解电容老化导致容值跌落或 ESR 剧增，交流旁路失效会直接把实验 1 输出峰峰值拉低至 $1.5\\,\\mathrm{V_{pp}}$ 以下。',
    corpusId: 'rep-lab1-003',
    problemId: 'prob-lab1-ce-proof',
  },
  {
    id: 'f-gen-avg',
    category: 'algorithm',
    chapterLabel: '仪器实测 · 四板斧降噪',
    name: '示波器 Average N 次同步平均降噪规律',
    formulaLatex: '$$\\sigma_{\\text{avg}}=\\frac{\\sigma}{\\sqrt{N}}\\implies N=256\\text{ 时随机噪声标准差降至 }\\frac{1}{16}$$',
    explanation: '配合 CH1 稳定触发源、HF Reject 高频抑制与 Trigger Level 50%，可将 $20\\,\\mathrm{mV_{pp}}$ 极小信号上叠加的 $4\\sim 5\\,\\mathrm{mV}$ 环境白噪声压低一个数量级，消除虚高 $20\\%\\sim 25\\%$ 的读数误差。',
    pitfall: '不可选择 Noise Reject（噪声抑制会抬高触发滞回，易漏触发或误滤小信号），且绝不能靠按 Stop 冻结抖动波形读数。',
    corpusId: 'rep-lab4-006',
    problemId: 'prob-lab4-vsfb',
  },
  {
    id: 'f-gen-rel-err',
    category: 'algorithm',
    chapterLabel: '报告撰写 · 误差分析',
    name: '硬件实测与仿真相对偏差计算式',
    formulaLatex: '$$\\delta=\\frac{X_{\\text{实测}}-X_{\\text{仿真}}}{X_{\\text{仿真}}}\\times 100\\%$$',
    explanation: '报告误差对比表统一用该式量化偏差并归因：电阻 $1\\%\\sim 5\\%$ 公差、实物 9013 与 2N2222A 参数差异、万用表末位量化、信号源内阻分压及反馈网络负载效应。',
    pitfall: '在负反馈闭环状态下，实测相对仿真的偏差由开环 $-5.68\\%$ 收敛至闭环带载 $-0.47\\%$，直观印证负反馈对器件离散性的抑制。',
    corpusId: 'rep-lab4-009',
    problemId: 'prob-lab4-loading',
  },
  {
    id: 'f-lab5-slew',
    category: 'algorithm',
    chapterLabel: '实验5 · 非理想修正',
    name: '运放压摆率 SR 引起的边沿翻转耗时估算',
    formulaLatex: '$$\\Delta t_{\\text{edge}}\\approx\\frac{\\Delta u_o}{\\mathrm{SR}}=\\frac{20\\,\\mathrm{V}}{0.5\\,\\mathrm{V/\\mu s}}=40\\,\\mu\\mathrm{s}$$',
    explanation: '实验 5 中 `UA741CD` 压摆率约 $0.5\\,\\mathrm{V/\\mu s}$，在 $\\pm 10\\,\\mathrm{V}$ 间翻转耗时约 $30\\sim 40\\,\\mu\\mathrm{s}$，占半周期 $500\\,\\mu\\mathrm{s}$ 的 $6\\%\\sim 8\\%$，梯形边沿折减积分面积约 $3\\%$，需将 $R_8$ 从 $5.1\\,\\mathrm{k}\\Omega$ 微调至 $4.8\\,\\mathrm{k}\\Omega$。',
    pitfall: '独立仿真采用理想 $1\\,\\mu\\mathrm{s}$ 脉冲源驱动第三级看不到该效应，必须通过四运放整机级联仿真才能发现并修正。',
    corpusId: 'rep-lab5-015',
    problemId: 'prob-lab5-load',
  },
];

export const SPECIAL_TOPICS: SpecialTopic[] = [
  {
    id: 'topic-lab1-ce',
    num: 1,
    group: 'linear',
    groupLabel: '实验1–2 · 分立单级与级联放大',
    examWeight: '老师新增必证题',
    title: '实验 1 旁路电容 CE 对三大指标定量证明与现场排错',
    shortTitle: '实验1 · CE 证明与失真',
    subtitle: '回应老师课堂原话“用公式和数据说话”：从静态 Q 点、小信号公式到 1.5 Vpp 验收排错与饱和/截止失真全贯通',
    keyTakeaways: [
      { label: '静态 Q 点不变', body: '稳态直流下电容 $C_E$ 等效开路，接通或断开 $C_E$ 时直流通路总发射极电阻恒为 $R_{e1}+R_{e2}=1.1\\,\\mathrm{k}\\Omega$，$U_{BQ},U_{CQ},U_{EQ}$ 严格不变。' },
      { label: '|Au| 骤降近九成', body: '断开 $C_E$ 后未旁路交流射极电阻由 $100\\,\\Omega$ 增至 $1.1\\,\\mathrm{k}\\Omega$，空载 $|A_u|$ 仿真由 $20.314$ 降至 $2.137$（降 $89.5\\%$），实测由 $18.785$ 降至 $2.115$（降 $88.7\\%$）。' },
      { label: 'Ri 升至趋近 Rb', body: '基极看入阻抗 $[r_{be}+(1+\\beta)R_{E,\\mathrm{ac}}]$ 由 $25.95\\,\\mathrm{k}\\Omega$ 增至 $246.95\\,\\mathrm{k}\\Omega$，与 $R_b=9.56\\,\\mathrm{k}\\Omega$ 并联后 $R_i$ 仿真由 $6.943\\,\\mathrm{k}\\Omega$ 升至 $9.189\\,\\mathrm{k}\\Omega$（$+32.3\\%$）。' },
      { label: 'Ro 仅微增 +0.4%', body: '计入 $r_{ce}=V_{AF}/I_{CQ}\\approx 66.3\\,\\mathrm{k}\\Omega$ 后 $R_{o,\\mathrm{BJT}}$ 远大于 $R_c=2.4\\,\\mathrm{k}\\Omega$，并联后仿真仅从 $2.388\\,\\mathrm{k}\\Omega$ 微增至 $2.398\\,\\mathrm{k}\\Omega$。' },
      { label: '1.5 Vpp 现场排错三步', body: '接入 $C_E$ 空载输出低于 $1.5\\,\\mathrm{V_{pp}}$ 时不直接换板：断开原 $C_E$ 实线 -> 短导线借用同板对称电容 -> 换分立 $\\ge 47\\,\\mu\\mathrm{F}$ 电解电容且正接正、负接负。' },
    ],
    tables: [
      {
        title: '实验 1 接入与断开 CE 三大指标三方定量对照',
        headers: ['性能指标', '接入 CE（仿真/实测）', '断开 CE（仿真/实测）', '变化趋势与幅度'],
        rows: [
          ['空载增益 Au', '-20.314 / -18.785', '-2.137 / -2.115', '大幅下降（-89.5% / -88.7%）'],
          ['带载 2.4kΩ 增益 Au', '-10.183 / -9.903', '-1.069 / 未单测', '大幅下降（-89.5%）'],
          ['输入电阻 Ri (kΩ)', '6.943 / 5.900', '9.189 / 未单测', '明显增大（+32.3%），趋近 Rb=9.56kΩ'],
          ['输出电阻 Ro (kΩ)', '2.388 / 2.153', '2.398 / 未单测', '仅微增（+0.4%），近似恒等于 Rc'],
        ],
      },
    ],
    codeBlanks: [
      {
        id: 'cb-lab1-ce',
        title: '公式挖空自测：CE 断开前后三大指标与失真判断',
        lang: 'formula',
        caption: '点击空白处检验能否直接默写实验 1 核心计算表达式',
        pieces: [
          { code: '接入 CE 空载：R_E,ac = ' },
          { blank: { id: 'b1', label: '接CE射极电阻', answer: '100 Ω (Re1)', explain: 'Re2=1kΩ 被 100μF 旁路电容交流短路，仅保留 Re1=100Ω。' } },
          { code: '；断开 CE 空载：R_E,ac = ' },
          { blank: { id: 'b2', label: '断CE射极电阻', answer: '1.1 kΩ (Re1+Re2)', explain: '直交流射极电阻均为 Re1+Re2=1.1kΩ，局部负反馈剧增。' } },
          { code: '\n输入电阻上限：R_i < R_b = R_b1 || R_b2 = ' },
          { blank: { id: 'b3', label: '偏置并联上限', answer: '9.56 kΩ', explain: '47kΩ ∥ 12kΩ = 9.56kΩ，无论断 CE 后基极阻抗多大都受 Rb 钳制。' } },
          { code: '\n饱和失真（Rb1=22kΩ，Q点过高）削去共射输出波形的 ' },
          { blank: { id: 'b4', label: '饱和削波位置', answer: '负半周（底部）', explain: '输入正半周使管子进入饱和，共射反相后对应输出负半周底部削平。' } },
        ],
      },
    ],
    pitfalls: [
      '报告中只写“断开 CE 增益变小、Ri 变大”没有公式和数据证明会被老师判不合格。',
      '测 Ri 时必须从 B 端串入 Rs=5.1kΩ；测 Ro 时必须改回 A 端并保持 CE 接入以提高信噪比。',
      '100μF 与旧课件 47μF 在 1kHz 下容抗仅差 1.8Ω，实测与仿真应以实验板丝印 100μF 为准。',
    ],
    textbookCorpusIds: ['rep-lab1-005', 'rep-lab1-012', 'rep-lab1-015'],
    pptRef: { docFile: 'lab1-slides.pdf', slideNum: 4, label: '实验1思考题页' },
    relatedProblemIds: ['prob-lab1-ce-proof', 'prob-lab1-ri-ro', 'prob-lab1-distortion'],
    drillRule: { label: '专练实验 1 全部题目', chapters: ['lab1'], pattern: '', maxCount: 30 },
  },
  {
    id: 'topic-lab2-1p5x',
    num: 2,
    group: 'linear',
    groupLabel: '实验1–2 · 分立单级与级联放大',
    examWeight: '实验 2 红字下划线拓展题',
    title: '实验 2 两级 Q 点差异化与板端合法 1.5 倍增益改进',
    shortTitle: '实验2 · 级联与 1.5 倍改进',
    subtitle: '严格遵守“不动 Q 点 + 无法串联 + 仅用现有插孔并联 + 显示最大最小值验证对称无失真”四项老师课堂硬性要求',
    keyTakeaways: [
      { label: '两级 Q 点差异化', body: '第一级低电流（$I_{CQ1}\\approx 0.90\\,\\mathrm{mA}, U_{CEQ1}\\approx 8.41\\,\\mathrm{V}$）换取高 $R_{i1}$、低噪声与低功耗；第二级中点高电流（$I_{CQ2}\\approx 1.96\\,\\mathrm{mA}, U_{CEQ2}\\approx 5.89\\,\\mathrm{V}\\approx V_{CC}/2$）换取大对称动态摆幅与强带载驱动。' },
      { label: '板端合法并联拓扑', body: '实验板在 $R_{e1}=200\\,\\Omega$ 与 $R\'_{e1}=1.6\\,\\mathrm{k}\\Omega$ 之间没有引出插孔，可用端子只有 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$，故将 $R_g=316\\,\\Omega$ 串联 $C_g=100\\,\\mu\\mathrm{F}$ 接于 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 之间。' },
      { label: '公式定量推导', body: '交流下 $C_{e1}$ 与 $C_g$ 均短路至地，$R_g\\parallel R_{e1}=123.4\\,\\Omega$ 使第一级增益精确提升 $1.5$ 倍（初算 $322\\,\\Omega$，计入有限容抗与 $r_{ce1}$ 微调选 E96 阻值 $316\\,\\Omega$）。' },
      { label: '最大最小值对称判据', body: '不能只看峰峰值！实测仿真 $U_{o,\\max}=+1.9837\\,\\mathrm{V}$、$U_{o,\\min}=-2.0557\\,\\mathrm{V}$（游标 $+1.992\\,\\mathrm{V}/-2.027\\,\\mathrm{V}$），正负峰差仅 $3.5\\%$，确认无单侧微弱削波。' },
    ],
    tables: [
      {
        title: '实验 2 改进前后 Multisim 14.3 关键指标对照',
        headers: ['对比项', '原电路（空载）', '改进电路（E1-GND 接 316Ω+100μF）', '核对结论'],
        rows: [
          ['第一级 Q 点 UB1/UC1/UE1', '2.265 / 10.053 / 1.615 V', '2.265 / 10.053 / 1.615 V', '五位小数完全不变'],
          ['第二级 Q 点 UB2/UC2/UE2', '2.829 / 8.213 / 2.159 V', '2.829 / 8.213 / 2.159 V', '五位小数完全不变'],
          ['总输出峰峰值 Uo,pp', '2.6893 V (游标 2.675 V)', '4.0394 V (游标 4.020 V)', '提升 1.502× / 1.503×'],
          ['输出最大/最小值', '+1.3267 V / -1.3626 V', '+1.9837 V / -2.0557 V', '对称无失真（远小于 UCEQ2）'],
        ],
      },
    ],
    codeBlanks: [
      {
        id: 'cb-lab2-1p5x',
        title: '推导挖空：两级 1.5 倍增益改进关键参数',
        lang: 'formula',
        caption: '核对板端约束、隔直电容与 E96 标准阻值',
        pieces: [
          { code: '实验板外接支路必须跨接在 ' },
          { blank: { id: 'b1', label: '合法板端插孔', answer: 'E1 与 GND 之间', explain: 'Re1 与 R\'e1 中间无引出插孔，且禁止剪断串联。' } },
          { code: '，串联电容 C_g = 100 μF 的作用是 ' },
          { blank: { id: 'b2', label: '电容作用', answer: '隔直通交，确保两级静态 Q 点完全不变', explain: '直流下 Cg 开路不改变偏置，1kHz 交流下容抗仅 1.59Ω 实现 Rg 与 Re1 并联。' } },
          { code: '\n理论初算 R_g = 322 Ω，计入有限容抗后 Multisim 最终选值 ' },
          { blank: { id: 'b3', label: '最终阻值', answer: '316 Ω', explain: 'E96 标准阻值，仿真实得总增益 157.972，恰为原值 105.175 的 1.502 倍。' } },
        ],
      },
    ],
    pitfalls: [
      '测 Uo1（第二级基极 C 点，叠加 2.84 V 直流）时若示波器误用 DC 耦合，放大档位看毫伏交流会把波形顶出屏幕。',
      '实验 2 开环测试期间严禁闭合板底跨级负反馈支路 Cf/Rf，否则总增益会从约 100 倍暴跌至十几倍。',
      '实测外接负载为 1.8 kΩ（非课件标注 2.0 kΩ），误差对比与反推 Ro 必须代入真实阻值 1.8 kΩ。',
    ],
    textbookCorpusIds: ['rep-lab2-003', 'rep-lab2-008', 'rep-lab2-014'],
    pptRef: { docFile: 'lab2-slides.pdf', slideNum: 4, label: '实验2思考题页' },
    relatedProblemIds: ['prob-lab2-qpoint', 'prob-lab2-coupling', 'prob-lab2-1p5x'],
    drillRule: { label: '专练实验 2 全部题目', chapters: ['lab2'], pattern: '', maxCount: 28 },
  },
  {
    id: 'topic-lab3-cmrr',
    num: 3,
    group: 'tree',
    groupLabel: '实验3–4 · 差动直流与负反馈工程',
    examWeight: '差动核心对比与 CMRR',
    title: '实验 3 双尾结构 CMRR 350 倍跃升、1% 失配与 50Ω 分压',
    shortTitle: '实验3 · 双尾 CMRR 与失配',
    subtitle: '掌握两路隔离串联 ±12V 供电、≤5mV 直流调零、单源一拖二纯共模、中心差分消零偏与 1kHz 板端分压衰减',
    keyTakeaways: [
      { label: '差模不变、共模悬殊', body: '差模下公共射极电位近似不动，两尾差模增益几乎相等（实测 $V_3:-32.78$ vs $R_{e1}:-32.60$）；共模下 $V_3$ 动态内阻极大，单端 CMRR 仿真达 $81.36\\,\\mathrm{dB}$，胜 $R_{e1}$ 尾（$30.42\\,\\mathrm{dB}$）$350$ 倍。' },
      { label: '单源一拖二纯共模', body: '若两台独立直流源存在 $10\\,\\mathrm{mV}$ 偏差，经 $-33$ 倍差模放大即产生 $330\\,\\mathrm{mV}$ 虚假输出彻底淹没共模响应；必须用单源一分二同步驱动两基极。' },
      { label: '1% 失配静态零偏 vs 共模斜率', body: 'Multisim 令 $R_{c1}=10.1\\,\\mathrm{k}\\Omega$（$+1\\%$ 失配）即产生 $-56.8\\,\\mathrm{mV}$ 静态零偏，但 $V_3$ 尾在 $\\pm 0.1\\,\\mathrm{V}$ 共模下变动仅 $1\\,\\mu\\mathrm{V}$，须用中心差分 $A_c^{\\pm}$ 区分零偏与共模斜率。' },
      { label: 'AFG 50Ω/510Ω 分压', body: '1 kHz 交流单端设定 $150\\,\\mathrm{mV_{pp}}$ 时，$50\\,\\Omega$ 内阻与 $R_{b1}=510\\,\\Omega$ 分压使板端实际仅 $136.6\\,\\mathrm{mV_{pp}}$（实测 $136.2\\,\\mathrm{mV_{pp}}$），与仿真增益误差仅 $+0.12\\%$。' },
    ],
    tables: [
      {
        title: '实验 3 两种互斥尾部核心实测与仿真对比',
        headers: ['指标', 'Re1 = 10 kΩ 尾（仿真 / 实测）', 'V3 恒流源尾（仿真 / 实测）', '物理机制'],
        rows: [
          ['零输入静态 UCQ1/UCQ2', '6.405 V / 6.39 V', '6.261 V / 6.22 V', '两尾静态尾电流相近（~1.15mA）'],
          ['双端差模增益 Ad,双', '-32.552 / -32.60', '-32.723 / -32.78', '差模公共射极近似虚地，尾部几乎不起作用'],
          ['单端共模增益 Ac1', '-0.4903 / -0.50', '-0.00140 / -0.05(受表头分辨率限)', 'V3 动态输出内阻远大于 10kΩ'],
          ['单端 CMRR', '33.2 (30.42 dB) / 34.4', '11689 (81.36 dB) / ≥327', 'V3 共模抑制能力提升 350 倍'],
        ],
      },
    ],
    pitfalls: [
      '调零是指跨测 Uod = UC1 - UC2 ≤ 5 mV，不是把集电极对地电位调成 0 V（UC1、UC2 对地仍约 6.2–6.4 V）。',
      '绝对不能在未带载时调好可调直流源再接入，必须接入电路带载后边测板端边校准至目标电压。',
      '实验中金色头导线插孔偏松易引起毫伏级接触漂移，应优先使用银色头导线。',
    ],
    textbookCorpusIds: ['rep-lab3-002', 'rep-lab3-005', 'rep-lab3-008'],
    pptRef: { docFile: 'lab3-slides.pdf', slideNum: 5, label: '实验3数据处理页' },
    relatedProblemIds: ['prob-lab3-zero', 'prob-lab3-cmrr', 'prob-lab3-ac'],
    drillRule: { label: '专练实验 3 全部题目', chapters: ['lab3'], pattern: '', maxCount: 30 },
  },
  {
    id: 'topic-lab4-vsfb',
    num: 4,
    group: 'tree',
    groupLabel: '实验3–4 · 差动直流与负反馈工程',
    examWeight: '负反馈公式精确验证',
    title: '实验 4 电压串联负反馈与 2.2 kΩ 反馈网络负载效应修正',
    shortTitle: '实验4 · 电压串联与负载修正',
    subtitle: '为什么直接套用 Auf = Au/(1+AuFuu) 会高估 7.6%？拆环负载修正如何把理论误差压低至 -0.87%',
    keyTakeaways: [
      { label: '输出电阻狂降 92.25%', body: '加入跨级 $R_f=2\\,\\mathrm{k}\\Omega, C_f=10\\,\\mu\\mathrm{F}$ 后，实测开环 $R_o=1886.8\\,\\Omega$ 降至闭环 $R_{of}=146.1\\,\\Omega$，带 $1993\\,\\Omega$ 负载保持率从 $51.37\\%$ 升至 $93.17\\%$。' },
      { label: '闭环误差收敛', body: '硬件相对仿真偏差由开环空载 $-5.68\\%$ 收敛至闭环带载 $-0.47\\%$，以实测数据证明负反馈大幅降低对晶体管参数离散性的敏感度。' },
      { label: '2.2 kΩ 反馈网络负载修正', body: '反馈支路 $R_f+R_{e1}=2.2\\,\\mathrm{k}\\Omega$ 并联在开环输出端 $R_o\\approx 1.89\\,\\mathrm{k}\\Omega$ 上，实际有效开环增益由 $99.41$ 折减为 $A\'_u=53.51$，修正后理论闭环增益 $9.124$ 与实测 $9.204$ 仅差 $-0.87\\%$。' },
      { label: '局部 vs 跨级负反馈辨析', body: '未旁路的 $R_{e1}=200\\,\\Omega$ 与 $R_{e2}=130\\,\\Omega$ 本身就是各级局部电流串联负反馈电阻；实验所谓“开环/闭环”专指跨级 $R_f$--$C_f$ 支路的断开与闭合。' },
    ],
    tables: [
      {
        title: '忽略 vs 计入 2.2 kΩ 反馈网络负载效应的理论验证对比',
        headers: ['验证模型', '开环增益', '反馈深度 D', '理论闭环 Auf', '实际闭环 Auf', '理论相对偏差'],
        rows: [
          ['硬件 · 忽略反馈负载', '99.41', '10.037', '9.904', '9.204', '+7.6%'],
          ['硬件 · 计入 2.2kΩ 负载', '53.51', '5.865', '9.124', '9.204', '-0.87%'],
          ['仿真 · 忽略反馈负载', '105.40', '10.581', '9.960', '9.308', '+7.0%'],
          ['仿真 · 计入 2.2kΩ 负载', '55.39', '6.036', '9.178', '9.308', '-1.40%'],
        ],
      },
    ],
    pitfalls: [
      '20 mVpp 极小信号不启用四板斧平均采样会叠入 4–5 mV 噪声造成 20%–25% 读数虚高，且须用 Function 精调纵向展开（8.95 mV/div）压低 ADC 量化误差。',
      '老师特别要求 RL 必须在断电隔离状态下用万用表实测（实测 1993 Ω），不可直接拿给定 2 kΩ 算输出电阻。',
    ],
    textbookCorpusIds: ['rep-lab4-002', 'rep-lab4-009', 'rep-lab4-010'],
    pptRef: { docFile: 'lab4-slides.pdf', slideNum: 3, label: '实验4数据处理页' },
    relatedProblemIds: ['prob-lab4-vsfb', 'prob-lab4-loading'],
    drillRule: { label: '专练实验 4 电压串联题', chapters: ['lab4'], pattern: '电压串联|负载效应|1993|Fuu', maxCount: 20 },
  },
  {
    id: 'topic-lab4-csfb',
    num: 5,
    group: 'tree',
    groupLabel: '实验3–4 · 差动直流与负反馈工程',
    examWeight: '老师提前打预防针拓展题',
    title: '实验 4 拓展题：纯分立电流串联负反馈 |Auf|≈2 双前提失效诊断',
    shortTitle: '实验4 · 电流串联双假设失效',
    subtitle: '精准破解老师课堂预告“做对了也一定出偏差”：从初版 1.637 偏低 18.1% 到修正后 2.0024（+0.12%）与 171.1 kΩ 恒流输出',
    keyTakeaways: [
      { label: '物理拓扑改造', body: '撤去 $R_f$，将 $R_L=2\\,\\mathrm{k}\\Omega$ 浮地串接在输出端 D 与 $C_f=10\\,\\mu\\mathrm{F}$ 之间，$C_f$ 回接第一级发射极 $\\mathrm{E}_1$，完整保留两级直流静态工作点不变。' },
      { label: '失效前提 1：深度负反馈破坏', body: '初选 $R_{e1}=1\\,\\mathrm{k}\\Omega$ 使第一级增益骤降至约 $1.7$ 倍，叠加第二级未旁路 $R_{e2}=130\\,\\Omega$ 后环路增益 $A_g F_{iu}$ 远未达到 $\\gg 1$，导致实际增益远低于 $R_L/R_{e1}$。' },
      { label: '失效前提 2：ie1 不可忽略', body: '流过反馈采样电阻 $R_{e1}$ 的实际电流为 $i_L+i_{e1}$，低增益下 $i_{e1}$ 相对 $i_L$ 比例显著，额外压降进一步拉低增益至 $1.637$（较目标 $2$ 低 $18.1\\%$）。' },
      { label: '两步精准修复', body: '将 $C_{e2}=100\\,\\mu\\mathrm{F}$ 上移至 $\\mathrm{E}_2$ 旁路全部 $1.13\\,\\mathrm{k}\\Omega$ 使开环跨导跃升约 $6$ 倍重新进入深度负反馈，并将 $R_{e1}$ 微调至 $970\\,\\Omega$（$R\'_{e1}=830\\,\\Omega$ 保持直流总阻 $1.8\\,\\mathrm{k}\\Omega$），实得 $|A_{uf}|=2.0024$。' },
      { label: '浮地差分与短路/开路验证', body: '必须差分测 $u_L=u_D-u_{\\mathrm{FB}}$（单端测 D 点误得 $3u_i$）；$R_L=1\\,\\mathrm{k}/2\\,\\mathrm{k}/3\\,\\mathrm{k}\\Omega$ 变载 3 倍而跨导仅漂 $1.15\\%$，反推 $R_{of}=171.1\\,\\mathrm{k}\\Omega$（较开环提升 86 倍）；短路 $1\\,\\Omega$ 反馈仍在，开路 $10\\,\\mathrm{M}\\Omega$ 反馈消失。' },
    ],
    tables: [
      {
        title: '拓展题电流串联负反馈 6 组 Multisim 仿真验证全表',
        headers: ['测试工况', '负载 RL', 'UL,pp (mV)', '|uL/ui|', '跨导 Gm (mA/V)', '核心物理意义'],
        rows: [
          ['初版方案 (Re1=1k, Ce2原位)', '2 kΩ', '33.019', '1.6371', '0.8186', '双前提失效，较目标 2 偏低 18.1%'],
          ['修正方案 (Ce2上移, Re1=970Ω)', '2 kΩ', '40.387', '2.0024', '1.0012', '精准命中 |Auf|≈2（+0.12%）'],
          ['变载小负载验证', '1 kΩ', '20.311', '1.0070', '1.0070', '跨导稳定，输出电流恒定'],
          ['变载大负载验证', '3 kΩ', '60.233', '2.9864', '0.9955', '变载 3 倍仅漂 1.15%，Rof=171.1 kΩ'],
          ['输出短路判别', '1 Ω', '0.020', '0.0010', '1.0100', 'Uf=20.15mV≠0，确为电流反馈'],
          ['输出开路判别', '10 MΩ', '3318.96', '164.55', '≈0', '反馈彻底消失，回归高增益开环'],
        ],
      },
    ],
    pitfalls: [
      '浮地负载 RL 两端均不接地，若把示波器单端探头直接接在 D 点对地，测到的是 uD = uL + uFB ≈ 3ui，会误以为增益变成了 3 倍。',
      '老师明确要求报告必须按“电路方案 -> 设计原理与建模 -> 波形与实测比值 -> 假设失效分析与修复 -> 总结”五节撰写，不可仅试出 2 倍直接贴图。',
    ],
    textbookCorpusIds: ['rep-lab4-013', 'rep-lab4-014', 'rep-lab4-016'],
    pptRef: { docFile: 'lab4-slides.pdf', slideNum: 3, label: '实验4拓展题页' },
    relatedProblemIds: ['prob-lab4-csfb'],
    drillRule: { label: '专练实验 4 电流串联拓展题', chapters: ['lab4'], pattern: '电流串联|CSFB|浮地|970|前提|171', maxCount: 20 },
  },
  {
    id: 'topic-lab5-waveform',
    num: 6,
    group: 'graph',
    groupLabel: '实验5 · 集成运放综合波形变换',
    examWeight: '6 学时自主综合设计与验收',
    title: '实验 5 四运放波形变换方案 C、压摆率微调与思考题两问',
    shortTitle: '实验5 · 四运放波形变换',
    subtitle: '±12V 单一标准双电源下由 ±3V 正弦同步生成 ±6V 方波、0–10V 方波与 0–6V 正半周上升三角波，四路误差全部低于 1%',
    keyTakeaways: [
      { label: '为何选用方案 C', body: '四运放模块化架构把稳压限幅（U1）、同相电平搬移（U2）、实用反相积分（U3）与反相斜率翻转搬移（U4）完全解耦，单级可独立验收且不把含 $+5\\,\\mathrm{V}$ 直流的 `UO2` 送入积分器。' },
      { label: '级联两项非理想微调', body: '`UA741CD` 压摆率 $0.5\\,\\mathrm{V/\\mu s}$ 使边沿耗时 $30\\sim 40\\,\\mu\\mathrm{s}$ 折减积分面积约 $3\\%$，需将 $R_8$ 从 $5.1\\,\\mathrm{k}\\Omega$ 微调为 $4.8\\,\\mathrm{k}\\Omega$；比较器饱和恢复不对称带来微小直流均值，微调 $R_{12}$ 由 $40\\,\\mathrm{k}\\Omega$ 至 $41\\,\\mathrm{k}\\Omega$（现场转 `RP1`）归零谷值。' },
      { label: '级间限流与带载差异', body: '$R_3=510\\,\\Omega$ 提供 $7.8\\,\\mathrm{mA}$ 维持深稳压，若误取 $3.3\\,\\mathrm{k}\\Omega$ 则被第三级抽干导致稳压失效；`UO2`/`UO3` 处于深度负反馈环内带 $1\\,\\mathrm{k}\\Omega$ 载稳定，未缓冲 `UO1` 接 $2\\,\\mathrm{k}\\Omega$ 降 $0.13\\,\\mathrm{V}$。' },
      { label: '思考题两问铁律', body: '不推荐调电源凑幅值（饱和压降离散温漂、破坏同板共轨、加重饱和恢复延迟、缩小共模范围、违背标准供电）；不能直连电压源抬电位（并联硬短路烧芯片、串联浮地冲突且示波器共地短接、串阻致高输出阻抗）。' },
    ],
    tables: [
      {
        title: '实验 5 完整四运放级联实时示波器实测 vs 设计目标与带载对比',
        headers: ['通道/工况', '设计目标 (V)', '课件参考 (V)', '整机级联实测 (V)', '峰峰值相对误差 / 结论'],
        rows: [
          ['IN 红（正弦基准）', '-3.00 ~ +3.00', '-2.850 ~ +2.985', '-2.975 ~ +2.960', '5.936 Vpp (-1.07%)'],
          ['UO1 品红（双向方波）', '-6.00 ~ +6.00', '-6.173 ~ +5.987', '-5.984 ~ +5.992', '11.976 Vpp (-0.20%)'],
          ['UO2 绿（单向方波）', '0.00 ~ +10.00', '-0.129 ~ +9.991', '+0.012 ~ +9.968', '9.956 Vpp (-0.44%)'],
          ['UO3 蓝（单向三角波）', '0.00 ~ +6.00', '+0.040 ~ +5.953', '+0.096 ~ +6.046', '5.950 Vpp (-0.83%)'],
          ['UO2/UO3 带 2kΩ / 1kΩ 载', '幅值稳定', '—', 'UO2 9.98Vpp / UO3 6.09Vpp', '深度负反馈 Rof≪1Ω 稳定'],
          ['限流不当 R3=3.3kΩ', '反面验证', '—', 'UO1 -5.39~+5.70V', '稳压失效，UO3 基线抬高 >2V'],
        ],
      },
    ],
    pitfalls: [
      '实验 5 所有波形含直流偏移，示波器全部通道必须设为 DC 耦合、5 V/div、纵轴零点归中，切勿沿用前四次实验的 AC 耦合。',
      '课堂 6 学时必须课前完成仿真方案，现场逐级通电检验并用 RP2 调峰峰值、RP1 调谷值贴合 0 V 基准线。',
    ],
    textbookCorpusIds: ['rep-lab5-008', 'rep-lab5-013', 'rep-lab5-018'],
    pptRef: { docFile: 'lab5-slides.pdf', slideNum: 9, label: '实验5思考题页' },
    relatedProblemIds: ['prob-lab5-arch', 'prob-lab5-load', 'prob-lab5-qa'],
    drillRule: { label: '专练实验 5 全部题目', chapters: ['lab5'], pattern: '', maxCount: 32 },
  },
];
