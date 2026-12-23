import { ALL_FORMULAS } from './formulasTopicsData';

export type CramCategoryId =
  | 'instructor'
  | 'formulas'
  | 'units'
  | 'corollaries'
  | 'conclusions'
  | 'templates'
  | 'playbooks';

export type CramRoiTier = 'S' | 'A';

export interface CramTable {
  caption?: string;
  headers: string[];
  rows: string[][];
}

export interface CramItem {
  id: string;
  category: CramCategoryId;
  roi: CramRoiTier;
  chapterId: string;
  chapterLabel: string;
  title: string;
  recallPrompt: string;
  coreAnswer: string;
  mnemonic: string;
  pitfall: string;
  code?: string;
  table?: CramTable;
  corpusId?: string;
  problemId?: string;
  topicId?: string;
  tags: string[];
}

export const CRAM_CATEGORY_META: Array<{
  id: CramCategoryId;
  label: string;
  shortLabel: string;
  tagline: string;
  roiHint: string;
}> = [
  {
    id: 'instructor',
    label: '老师课堂要求',
    shortLabel: '老师要求',
    tagline: '实验 1–5 任课老师随堂录音原话、评分红线、验收阈值与思考题附加要求（12 条一手整理）',
    roiHint: '直接决定报告与验收分数',
  },
  {
    id: 'formulas',
    label: '核心公式',
    shortLabel: '公式',
    tagline: '五大实验静态、动态、差动 CMRR、负反馈修正、运放波形变换与仪器实测 24 条核心公式',
    roiHint: '报告推导直接套用',
  },
  {
    id: 'units',
    label: '容抗与单位换算',
    shortLabel: '换算',
    tagline: '1 kHz 常用电容容抗、CMRR 分贝换算、峰峰值/峰值/有效值与示波器平均降噪速算',
    roiHint: '避免低级量纲错误',
  },
  {
    id: 'corollaries',
    label: '高频实验结论',
    shortLabel: '结论',
    tagline: '10 条写报告与答辩可直接引用的定量二级结论（带载减半、双端 2 倍、1% 失配 55 mV 等）',
    roiHint: '一秒定性兼定量',
  },
  {
    id: 'conclusions',
    label: '跨实验对照表',
    shortLabel: '对照表',
    tagline: '5 张高密度对照表：五大实验元件参数、四组负反馈特征、实测 vs 仿真收敛与波形耦合选型',
    roiHint: '横向对比不混淆',
  },
  {
    id: 'templates',
    label: '报告写作骨架',
    shortLabel: '写作骨架',
    tagline: '5 套标准报告撰写模板：数据处理、误差四维归因、拓展题五节范式与思考题作答结构',
    roiHint: '照着骨架写齐采分点',
  },
  {
    id: 'playbooks',
    label: '现场排错套路',
    shortLabel: '排错套路',
    tagline: '5 个实验室高频故障一步定位流程（CE<1.5V、信号源误接 OUT2、调零飘移、浮地 3 倍陷阱、RP1/RP2 微调）',
    roiHint: '实验室一次调通',
  },
];

const FORMULA_CRAM_ITEMS: CramItem[] = ALL_FORMULAS.map((f) => ({
  id: `cram-${f.id}`,
  category: 'formulas',
  roi: 'S',
  chapterId: f.chapterLabel.startsWith('实验1')
    ? 'lab1'
    : f.chapterLabel.startsWith('实验2')
      ? 'lab2'
      : f.chapterLabel.startsWith('实验3')
        ? 'lab3'
        : f.chapterLabel.startsWith('实验4')
          ? 'lab4'
          : f.chapterLabel.startsWith('实验5')
            ? 'lab5'
            : 'general',
  chapterLabel: f.chapterLabel,
  title: f.name,
  recallPrompt: `请默写「${f.name}」的完整公式，并说明其中每个物理量的实验测试条件。`,
  coreAnswer: `${f.formulaLatex}\n\n${f.explanation}`,
  mnemonic: f.explanation.slice(0, 64),
  pitfall: f.pitfall,
  corpusId: f.corpusId,
  problemId: f.problemId,
  tags: [f.chapterLabel, '核心公式'],
}));

const MANUAL_CRAM_ITEMS: CramItem[] = [
  // ==================== 1. 老师课堂要求 (12 条) ====================
  {
    id: 'cram-inst-01',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '实验1 · 老师新增思考题',
    title: 'CE 断开对三大指标的影响必须用数学公式与数据证明',
    recallPrompt: '老师在实验 1 课堂原话中，对「断开 CE 影响 Au、Ri、Ro」的写作方式提出了什么硬性要求？',
    coreAnswer: '不能只写定性文字或粘贴泛泛总结，必须写出包含 $R_{E,\\mathrm{ac}}$ 与 $r_{ce}$ 的小信号公式，代入实验参数定量证明：$|A_u|$ 从 $20.31$ 降至 $2.14$（降 $89.5\\%$），$R_i$ 从 $6.94\\,\\mathrm{k}\\Omega$ 升至 $9.19\\,\\mathrm{k}\\Omega$（$+32.3\\%$）且受 $R_b=9.56\\,\\mathrm{k}\\Omega$ 限制，$R_o$ 仅从 $2.388\\,\\mathrm{k}\\Omega$ 微增至 $2.398\\,\\mathrm{k}\\Omega$（$+0.4\\%$）。',
    mnemonic: '公式推导 + 仿真/实测对照表，缺一不可。',
    pitfall: '仅答“Ro 等于 Rc 不变”会扣分，应补充计入 Early 电阻 $r_{ce}$ 的微增解析式。',
    corpusId: 'rep-lab1-012',
    problemId: 'prob-lab1-ce-proof',
    topicId: 'topic-lab1-ce',
    tags: ['老师原话', '公式证明', 'CE'],
  },
  {
    id: 'cram-inst-02',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '实验1 · 现场验收阈值',
    title: '实验 1 输出低于 1.5 Vpp 时的三步排错顺序（不换整板）',
    recallPrompt: '实验 1 接入 CE 空载时输出峰峰值合格阈值是多少？低于该值时老师规定如何按顺序排查？',
    coreAnswer: '课堂验收阈值为 $U_{o,\\mathrm{pp}}>1.5\\,\\mathrm{V}$。若低于 $1.5\\,\\mathrm{V}$ 优先判定旁路电容 $C_E$ 失效或接触不良，禁止直接换板：第一步断开原 $C_E$ 实线；第二步用尽量短的导线借用同板对称位置的旁路电容；第三步若仍不足则换用 $\\ge 47\\,\\mu\\mathrm{F}$ 分立电解电容，注意“正接正、负接负”。',
    mnemonic: '1.5 V 红线：先断原线 -> 短线借对称 -> 换 ≥47μF 核正负。',
    pitfall: '电解电容反接会严重漏电损坏并拉垮静态电位。',
    corpusId: 'rep-lab1-009',
    topicId: 'topic-lab1-ce',
    tags: ['老师原话', '1.5V阈值', '排错'],
  },
  {
    id: 'cram-inst-03',
    category: 'instructor',
    roi: 'S',
    chapterId: 'general',
    chapterLabel: '通用 · 示波器四板斧',
    title: '小信号波形稳定测量「四板斧法」与两项禁令',
    recallPrompt: '请准确说出老师反复强调的 Tektronix 示波器“四板斧法”四步设置及两项禁止操作。',
    coreAnswer: '四步设置：（1）Trigger Source 选输入信号通道 CH1；（2）Trigger Coupling 选高频抑制 **HF Reject**（不选 Noise Reject）；（3）Trigger Level 按 **Set to 50%**；（4）Acquire Mode 选 **Average 256** 次平均。两项禁令：禁止靠按 AutoSet 碰运气，禁止在波形抖动时按 Stop 冻结读数；也不得用信号源面板值替代示波器实测 $U_{i,\\mathrm{pp}}$。',
    mnemonic: 'CH1 触发 -> HF Reject -> 50% 电平 -> Average 256。',
    pitfall: '实验 4 的 $20\\,\\mathrm{mV_{pp}}$ 小信号还须追加一步：用 Function 切换精调把垂直灵敏度调小（实测 $8.95\\,\\mathrm{mV/div}$）尽量纵向展开以压缩量化误差。',
    corpusId: 'rep-lab4-006',
    tags: ['老师原话', '四板斧', 'TBS1102C'],
  },
  {
    id: 'cram-inst-04',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '实验1 · 仿真型号指定',
    title: 'Multisim 用 Zetex 版 2N2222A 替代国产 9013',
    recallPrompt: '为什么 Multisim 仿真中要用 2N2222A（Zetex）替代实物实验板上的 9013？',
    coreAnswer: '9013 为国产三极管型号，Multisim 元件库内无原厂模型；老师指定选用 **Zetex** 厂商的 2N2222A 模型（$\\beta_F=220, V_{AF}=104\\,\\mathrm{V}$），其伏安与放大特性与 9013 最接近。选错厂商模型会导致仿真静态点与增益明显偏离硬件实测。',
    mnemonic: '9013 换 2N2222A 必认 Zetex 厂商。',
    pitfall: '原理图连线还须遵守横平竖直、无导线交叉规范，并留存清晰白底示波器截图。',
    corpusId: 'rep-lab1-007',
    tags: ['老师原话', 'Multisim', '2N2222A'],
  },
  {
    id: 'cram-inst-05',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab2',
    chapterLabel: '实验2 · 拓展题四项判分点',
    title: '实验 2 提高增益 1.5 倍的四条硬性限制',
    recallPrompt: '实验 2 课件红字拓展题（将 Au 提高 1.5 倍）中，老师口述了哪四条严格判分要求？',
    coreAnswer: '（1）两级静态工作点 $Q_1,Q_2$ 绝对不能动；（2）严格遵守实验板插孔限制——不可剪断串联，也不可跨接在无插孔的 $R_{e1}$ 两端，只能从 $\\mathrm{E}_1$ 与 $\\mathrm{GND}$ 间外接并联支路（$R_g=316\\,\\Omega$ 串 $C_g=100\\,\\mu\\mathrm{F}$）；（3）必须依托公式推导理论值；（4）示波器截图必须同时标出**最大值与最小值**（$+1.992\\,\\mathrm{V} / -2.027\\,\\mathrm{V}$），证明正负半周对称无削波。',
    mnemonic: 'Q 点零变化 · E1-GND 合法并联 · 公式推导 · 标最大最小值。',
    pitfall: '只贴峰峰值而不展示最大值和最小值，无法排除单侧微弱失真，会被扣分。',
    corpusId: 'rep-lab2-014',
    problemId: 'prob-lab2-1p5x',
    topicId: 'topic-lab2-1p5x',
    tags: ['老师原话', '1.5倍改进', '板端约束'],
  },
  {
    id: 'cram-inst-06',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab2',
    chapterLabel: '实验2 · 现场测量与合格线',
    title: '实验 2 必须双通道 AC 耦合、禁接 Cf/Rf、输出 > 1.6 Vpp',
    recallPrompt: '实验 2 测量 Uo1 与 Uo 时为何 CH1/CH2 必须全用 AC 耦合？空载总输出最低合格线是多少？',
    coreAnswer: '$U_{o1}$ 测点位于第二级基极，叠加在约 $2.84\\,\\mathrm{V}$ 直流电位之上，而交流信号仅约 $190\\,\\mathrm{mV_{pp}}$；用 DC 耦合放大档位看交流会把波形顶出屏幕，故两通道必须全设 AC 耦合。开环测试禁接板底跨级 $C_f/R_f$ 虚线支路；空载总输出须 $>1.6\\,\\mathrm{V_{pp}}$（实测 $2.600\\,\\mathrm{V_{pp}}$ 达标）。',
    mnemonic: '前级 2.84V 直流靠 AC 隔，开环禁接 Cf/Rf，空载过 1.6 V。',
    pitfall: '实验箱自带直流电源常偏低至 11.2–11.6 V，老师要求弃用实验箱电源，改用双通道稳压电源校准至 12.00 V（实测 12.02 V）。',
    corpusId: 'rep-lab2-007',
    tags: ['老师原话', 'AC耦合', '1.6V阈值'],
  },
  {
    id: 'cram-inst-07',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '实验3 · 双电源、导线与调零',
    title: '实验 3 隔离串联 ±12 V、带载校准、银色导线与 |Uod(0)| ≤ 5 mV',
    recallPrompt: '实验 3 搭建 ±12 V 双电源、选导线及调零时，老师强调了哪些关键现场规范？',
    coreAnswer: '（1）两路隔离稳压源左负接右正作公共 GND，左正接 $+12\\,\\mathrm{V}$、右负接 $-12\\,\\mathrm{V}$；（2）必须接入电路带载后边测板端边校准，绝不可空载调完再接；（3）优先选用银色头导线，避开易松动漂移的金色头导线；（4）200 mV 精细挡慢调 $R_p$ 使 $|U_{od}(0)|\\le 5\\,\\mathrm{mV}$（底线 $\\le 10\\,\\mathrm{mV}$）。',
    mnemonic: '左负右正做共地，带载校准选银头，调零压进 5 毫伏。',
    pitfall: '调零只是令 $U_{C1}-U_{C2}\\approx 0$，两管集电极对地电位仍为约 $6.2\\sim 6.4\\,\\mathrm{V}$。',
    corpusId: 'rep-lab3-009',
    problemId: 'prob-lab3-zero',
    tags: ['老师原话', '±12V串联', '银色导线', '调零'],
  },
  {
    id: 'cram-inst-08',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '实验3 · 共模接线与交流隐藏空',
    title: '纯共模必须单源「一拖二」与交流输入实测值必小于 150 mVpp',
    recallPrompt: '老师为什么反对用两台源测共模？为什么说实验 3 交流表格少了一个空且实际输入一定小于 150 mVpp？',
    coreAnswer: '双源独立调至 $0.1\\,\\mathrm{V}$ 哪怕差 $10\\,\\mathrm{mV}$，也会被 $-33$ 倍差模放大为 $330\\,\\mathrm{mV}$ 虚假输出淹没共模，故必须单源一分二同时接两输入端。交流单端设定 $150\\,\\mathrm{mV_{pp}}$ 时，信号源 $50\\,\\Omega$ 内阻与 $R_{b1}=510\\,\\Omega$ 分压使板端实际输入仅 $136.6\\,\\mathrm{mV_{pp}}$（实测 $136.2\\,\\mathrm{mV_{pp}}$），表格须补记板端实测输入再算增益。',
    mnemonic: '共模必须一拖二；150mV 经 50Ω/510Ω 分压实剩 136mV。',
    pitfall: '用面板值 150 mV 算单端增益会把 -16.63 错算成 -15.1，人为制造近 10% 假误差。',
    corpusId: 'rep-lab3-008',
    problemId: 'prob-lab3-ac',
    tags: ['老师原话', '一拖二', '50Ω分压'],
  },
  {
    id: 'cram-inst-09',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '实验4 · 实测负载与微弱信号',
    title: '实验 4 新增要求：断电隔离实测 RL 与 Function 精调展波形',
    recallPrompt: '实验 4 现场操作中，老师对负载电阻 RL 和 20 mVpp 示波器波形提出了哪两条特别要求？',
    coreAnswer: '（1）负载电阻 $R_L$ 不能直接按标印 $2\\,\\mathrm{k}\\Omega$ 录入，必须在断电隔离状态下用万用表欧姆挡实测阻值（实测 $1993\\,\\Omega$）后再代入输出电阻公式；（2）输入仅 $20\\,\\mathrm{mV_{pp}}$，在四板斧压细噪声后须按 Function 切换精调缩小垂直档位（实测 $8.95\\,\\mathrm{mV/div}$），让波形尽量纵向展开以压低 ADC 量化误差。',
    mnemonic: '断电隔离测 RL（1993Ω）；四板斧后 Function 精调展满屏。',
    pitfall: '通电或在路并联状态下用欧姆挡测电阻既不准确还可能损坏表头。',
    corpusId: 'rep-lab4-006',
    problemId: 'prob-lab4-vsfb',
    tags: ['老师原话', '隔离测RL', 'Function精调'],
  },
  {
    id: 'cram-inst-10',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '实验4 · 老师预告拓展题',
    title: '电流串联拓展题：做对了也会出现偏差（双假设失效诊断）',
    recallPrompt: '老师在实验 4 课堂预告“如果电流串联拓展题做对了，算出来的和实测的一定不一样”，背后的真实电路原因是什么？',
    coreAnswer: '按教科书简式 $|A_{uf}|\\approx R_L/R_{e1}$ 初选 $R_{e1}=1\\,\\mathrm{k}\\Omega$ 时，两条隐含前提同时失效：（1）第一级射极退化叠加第二级未旁路 $R_{e2}=130\\,\\Omega$，开环跨导增益骤降，不再满足深度负反馈前提 $A_g F_{iu}\\gg 1$；（2）第一级自身射极电流 $i_{e1}$ 流过 $R_{e1}$ 产生不可忽略的额外压降，不再满足 $i_{e1}\\ll i_L$。两者叠加使初版增益仅 $1.637$（偏低 $18.1\\%$）；将 $C_{e2}$ 上移全旁路 $\\mathrm{E}_2$ 并取 $R_{e1}=970\\,\\Omega$ 后精准达到 $2.0024$。',
    mnemonic: '两大前提齐失效：开环不够深 + ie1 不能省；上移 Ce2 + 调 Re1=970Ω 一步根治。',
    pitfall: '拓展题报告必须按 5 节结构写明“假设失效诊断与修复”，绝不能蒙出 2 倍直接贴图。',
    corpusId: 'rep-lab4-014',
    problemId: 'prob-lab4-csfb',
    topicId: 'topic-lab4-csfb',
    tags: ['老师原话', '预防针', '双假设失效'],
  },
  {
    id: 'cram-inst-11',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab5',
    chapterLabel: '实验5 · 课前通知与稳压管选型',
    title: '6 学时课前必须定型仿真，稳压管选 5.1 V 单稳管反向串联',
    recallPrompt: '实验 5 老师课前群通知给出了哪些稳压管库存与进度提醒？为什么双向 ±6 V 限幅优先选 5.1 V 而不是 6.2 V？',
    coreAnswer: '实验 5 共 6 学时且须现场搭出实物验收，必须课前完成仿真定型方案。实验室提供 $6.2\\,\\mathrm{V}$ 与 $5.1\\,\\mathrm{V}$ 两种单向稳压管：反向串联时导通总压降为 $U_Z+U_F$（反击穿 + 正向 $0.7\\,\\mathrm{V}$）。选用 $5.1\\,\\mathrm{V}$ 管（`1N4733A`）得 $5.1+0.7\\approx 5.8\\sim 6.0\\,\\mathrm{V}$（仿真精准 $\\pm 6.013\\,\\mathrm{V}$）；若用 $6.2\\,\\mathrm{V}$ 管则会升至 $\\pm 6.9\\,\\mathrm{V}$ 明显超标。',
    mnemonic: '单稳管反串要加 0.7V 正向压降：5.1 + 0.7 ≈ 6.0 V 刚好达标。',
    pitfall: '把 6.2 V 管直接反串会导致第一级方波偏高近 15%，连带影响后两级幅值。',
    corpusId: 'rep-lab5-008',
    problemId: 'prob-lab5-arch',
    topicId: 'topic-lab5-waveform',
    tags: ['老师通知', '1N4733A', '5.1V稳压管'],
  },
  {
    id: 'cram-inst-12',
    category: 'instructor',
    roi: 'S',
    chapterId: 'lab5',
    chapterLabel: '实验5 · 课件第 9 页两问',
    title: '实验 5 必答两问：禁调电源轨、禁直连电压源抬电位',
    recallPrompt: '请概括实验 5 课件第 9 页两道思考题的核心工程答案。',
    coreAnswer: '（1）为何不推荐调电源凑方波：运放饱和压降（$1.5\\sim 2\\,\\mathrm{V}$）离散且随负载/温度漂移、破坏 `MK-3A` 同板共享 $\\pm 12\\,\\mathrm{V}$ 电源轨导致后级无法输出 $+10\\,\\mathrm{V}$、加重深度饱和恢复延迟、压缩共模输入范围、违背标准供电规范。（2）为何不能直连直流电压源抬高输出电位：并联导致输出硬短路烧芯片；串联要求浮地电源易被示波器公共地线短接；串电阻会大幅抬高输出阻抗引起带载跌落。规范方案是用运放求和电路接入共地固定 $\\pm 12\\,\\mathrm{V}$ 轨。',
    mnemonic: '调电源毁共轨又飘移；接电压源并则短路、串则共地冲突。',
    pitfall: '回答第二问须同时覆盖“并联硬短路”、“串联浮地共地冲突”和“串阻降性能”三种试图接法。',
    corpusId: 'rep-lab5-018',
    problemId: 'prob-lab5-qa',
    topicId: 'topic-lab5-waveform',
    tags: ['课件思考题', '电源轨', '电平搬移'],
  },

  // ==================== 2. 容抗与单位换算 (6 条) ====================
  {
    id: 'cram-unit-01',
    category: 'units',
    roi: 'S',
    chapterId: 'general',
    chapterLabel: '换算 · 1 kHz 容抗速算',
    title: '1 kHz 下实验箱常见电容容抗速查表',
    recallPrompt: '在 $f=1\\,\\mathrm{kHz}$ 时，100 μF、47 μF、10 μF、100 nF 电容的容抗分别是多少？',
    coreAnswer: '按 $X_C=1/(2\\pi f C)$ 在 $1\\,\\mathrm{kHz}$ 下速算：',
    mnemonic: '100μF 约 1.6Ω，10μF 约 16Ω，每减 10 倍容抗乘 10。',
    pitfall: '100 nF 在 1 kHz 下容抗达 1.59 kΩ，不可当作旁路电容，而是实验 5 积分器的核心积分电容。',
    table: {
      headers: ['电容量 C', '1 kHz 容抗 XC', '典型实验用途'],
      rows: [
        ['100 μF', '1.59 Ω', '实验 1/2/4 发射极旁路电容 Ce、1.5 倍外接 Cg'],
        ['47 μF', '3.39 Ω', '实验 1 旧课件标注 Ce / 现场替代最小容值'],
        ['10 μF', '15.9 Ω', '实验 1/2/4 耦合电容 C1–C3、跨级反馈电容 Cf'],
        ['100 nF', '1.59 kΩ', '实验 5 实用反相积分器积分电容 C1'],
      ],
    },
    tags: ['容抗', '1kHz'],
  },
  {
    id: 'cram-unit-02',
    category: 'units',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '换算 · 分贝与倍数',
    title: '电压增益与 CMRR 常用分贝值速查',
    recallPrompt: 'CMRR 为 33 倍、327 倍、1000 倍、11689 倍分别对应多少 dB？电压下降一半对应多少 dB？',
    coreAnswer: '按 $20\\log_{10}(K)$ 计算：电压降为 $0.707$ 倍为 $-3\\,\\mathrm{dB}$，降为 $0.5$ 倍为 $-6\\,\\mathrm{dB}$；$33.2\\to 30.42\\,\\mathrm{dB}$，$327\\to 50.3\\,\\mathrm{dB}$，$1000\\to 60\\,\\mathrm{dB}$，$11689\\to 81.36\\,\\mathrm{dB}$。',
    mnemonic: '电压乘 10 加 20 dB，乘 2 加 6 dB。',
    pitfall: '电压比与 CMRR 系数是 $20\\log_{10}$，切勿错写成 $10\\log_{10}$。',
    tags: ['dB', 'CMRR'],
  },
  {
    id: 'cram-unit-03',
    category: 'units',
    roi: 'S',
    chapterId: 'general',
    chapterLabel: '换算 · 正弦波幅值',
    title: '峰峰值 Vpp、峰值 Vpk 与有效值 Vrms 换算',
    recallPrompt: 'Multisim 交流电源设定的是峰值还是峰峰值？实验 1 的 80 mVpp 与实验 5 的 ±3 V 分别如何填入？',
    coreAnswer: '正弦波满足 $U_{\\mathrm{pp}}=2U_{\\mathrm{pk}}=2\\sqrt{2}U_{\\mathrm{rms}}$。Multisim `AC_VOLTAGE` 默认参数为峰值 $V_{\\mathrm{pk}}$：实验 1 目标 $80\\,\\mathrm{mV_{pp}}$ 填 $40\\,\\mathrm{mV_{pk}}$；实验 2 目标 $25.6\\,\\mathrm{mV_{pp}}$ 填 $12.8\\,\\mathrm{mV_{pk}}$；实验 4 目标 $20.2\\,\\mathrm{mV_{pp}}$ 填 $10.1\\,\\mathrm{mV_{pk}}$；实验 5 目标 $\\pm 3\\,\\mathrm{V}$ 填 $3\\,\\mathrm{V_{pk}}$（$6\\,\\mathrm{V_{pp}}$）。',
    mnemonic: 'Multisim 电源填 Vpk = Vpp / 2；示波器报告统一读 Vpp。',
    pitfall: '若把峰峰值直接当峰值填入 Multisim，输入会翻倍直接触发削波失真。',
    tags: ['Vpp', 'Vpk', 'Multisim'],
  },
  {
    id: 'cram-unit-04',
    category: 'units',
    roi: 'A',
    chapterId: 'lab5',
    chapterLabel: '换算 · 时间常数与占空比',
    title: '1 kHz 周期、半周期与实用积分器时间常数比例',
    recallPrompt: '实验 5 中 $f=1\\,\\mathrm{kHz}$、$R_{10}=51\\,\\mathrm{k}\\Omega$、$C_1=100\\,\\mathrm{nF}$ 时，半周期与直流时间常数各是多少？',
    coreAnswer: '周期 $T=1/1000=1.0\\,\\mathrm{ms}$，半周期 $T/2=500\\,\\mu\\mathrm{s}$；积分级直流时间常数 $\\tau_{\\mathrm{DC}}=R_{10}C_1=51\\times 10^3\\times 100\\times 10^{-9}=5.1\\,\\mathrm{ms}=10.2\\times(T/2)$，线性度相对理想直线偏差仅 $\\frac{1}{3}(T/4\\tau_{\\mathrm{DC}})^2=0.08\\%$。',
    mnemonic: 'τ_DC ≥ 10 倍半周期，既保线性又防偏置饱和。',
    pitfall: '$R_{10}$ 过小会使三角波斜边明显弯曲成指数弧线，$R_{10}$ 过大则直流漂移放大加剧。',
    tags: ['时间常数', '积分器'],
  },
  {
    id: 'cram-unit-05',
    category: 'units',
    roi: 'A',
    chapterId: 'general',
    chapterLabel: '换算 · 电阻 kΩ 与电流 mA',
    title: '静态电流估算中的“伏/千欧 = 毫安”口算规则',
    recallPrompt: '为什么报告里写 $I_{EQ}=U_{EQ}/1.1$ 直接得出毫安？使用时有哪些边界注意？',
    coreAnswer: '电压单位取 $\\mathrm{V}$、电阻单位取 $\\mathrm{k}\\Omega$ 时，商的单位自动为 $\\mathrm{mA}$（$\\mathrm{V}/\\mathrm{k}\\Omega=\\mathrm{mA}$）；同理 $26\\,\\mathrm{mV}/I_{EQ}(\\mathrm{mA})=r_e(\\Omega)$。',
    mnemonic: '伏除千欧得毫安，毫伏除毫安得欧姆。',
    pitfall: '混入 $\\Omega$（如 $R_{e1}=100\\,\\Omega=0.1\\,\\mathrm{k}\\Omega$）时务必先统一成 $\\mathrm{k}\\Omega$ 再相加。',
    tags: ['量纲', '速算'],
  },
  {
    id: 'cram-unit-06',
    category: 'units',
    roi: 'A',
    chapterId: 'lab3',
    chapterLabel: '换算 · 万用表分辨率限制',
    title: '数字万用表 20 V 挡 0.01 V 末位量化对实测 CMRR 的影响',
    recallPrompt: '为什么实验 3 中 V3 恒流源尾仿真单端 CMRR 达 11689，而硬件万用表实测只能写出 ≥327？',
    coreAnswer: '集电极对地直流电位约 $6.22\\,\\mathrm{V}$，须用 20 V 直流挡测量，末位分辨力仅 $0.01\\,\\mathrm{V}$；正负 $\\pm 0.1\\,\\mathrm{V}$ 共模下真实单端变化仅约 $0.28\\,\\mathrm{mV}$，远低于表头最小跳字 $10\\,\\mathrm{mV}$，因此按表头跳变 $0.01\\,\\mathrm{V}$ 算得 $|A_{c1}|\\le 0.05$，仅能给出下界 $\\mathrm{CMRR}\\ge 327$（$50.3\\,\\mathrm{dB}$）。',
    mnemonic: '表头 10 mV 分辨力遮住 0.3 mV 真变动，须明示仪器分辨上限。',
    pitfall: '若把 $U_{C2}$ 未跳字（$0.00$）直接当成除数 $0$ 写成 $\\mathrm{CMRR}=\\infty$，在实验报告中不严谨。',
    tags: ['量化误差', 'CMRR'],
  },

  // ==================== 3. 高频实验二级结论 (8 条) ====================
  {
    id: 'cram-cor-01',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '实验1 · 二级结论',
    title: 'RL = Rc 时单管共射带载增益近似降为空载一半',
    recallPrompt: '实验 1 接入 $R_L=R_c=2.4\\,\\mathrm{k}\\Omega$ 时，增益降幅理论、仿真、实测分别是多少？',
    coreAnswer: '交流负载 $R\'_L=R_c\\parallel R_L=R_c/2$，理论增益降幅恰为 $50.0\\%$；仿真降 $49.87\\%$（$-20.314\\to -10.183$），实测降 $47.28\\%$（$-18.785\\to -9.903$）。',
    mnemonic: '带载等于 Rc，增益砍一半。',
    pitfall: '若带载增益几乎不降，则电路处于深度电压负反馈而非开环共射。',
    tags: ['二级结论', '带载衰减'],
  },
  {
    id: 'cram-cor-02',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '实验1 · 二级结论',
    title: '局部射极负反馈越深，硬件与仿真的模型偏差越小',
    recallPrompt: '为什么实验 1 断开 CE 后实测相对仿真误差从 -7.53% 缩小到 -1.03%？',
    coreAnswer: '断开 $C_E$ 后 $R_{E,\\mathrm{ac}}=1.1\\,\\mathrm{k}\\Omega\\gg r_e\\approx 16.5\\,\\Omega$，增益近似只取决于电阻比 $-R\'_L/R_{E,\\mathrm{ac}}$，大幅削弱了实物 9013 与仿真 2N2222A 之间 $\\beta$ 和 $r_{be}$ 的差异。',
    mnemonic: '负反馈加深，管子参数让位给电阻比。',
    pitfall: '同样规律在实验 4 中体现为开环误差 -5.68% 收敛至闭环带载 -0.47%。',
    tags: ['负反馈收敛', '误差分析'],
  },
  {
    id: 'cram-cor-03',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab2',
    chapterLabel: '实验2 · 二级结论',
    title: '阻容耦合级间隔离：外接负载只影响末级 Au2，几乎不动前级 Au1',
    recallPrompt: '实验 2 接入 1.8 kΩ 负载后，第一级与第二级增益各自如何变化？',
    coreAnswer: '第二级共射晶体管单向传输隔离了输出负载，$R_L$ 仅并联于末级 $R_{c2}=2.0\\,\\mathrm{k}\\Omega$；实测第一级 $|A_{u1}|$ 保持在 $7.34\\sim 7.45$ 基本不变，而第二级 $|A_{u2}|$ 从 $13.830$ 降至 $6.614$，总增益降幅 $51.46\\%$。',
    mnemonic: '后级扛负载，前级稳如山。',
    pitfall: '利用该降幅可直接反推末级输出电阻 $R_o=1.8\\times(101.523/49.276-1)=1.908\\,\\mathrm{k}\\Omega\\approx R_{c2}$。',
    tags: ['级间隔离', '实验2'],
  },
  {
    id: 'cram-cor-04',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '实验3 · 二级结论',
    title: '差动电路双端差模输出严格是单端的 2 倍；双端输入与单端输入差模输出近乎相等',
    recallPrompt: '比较实验 3 中双端/单端输出以及 (+0.1,-0.1) 与 (+0.2,0) 两种输入的输出规律。',
    coreAnswer: '差模激励下 $\\Delta U_{C1}=-\\Delta U_{C2}$，故双端输出 $|A_{d,\\text{双}}|=2|A_{d1}|=2|A_{d2}|$（实测 $-32.78$ vs $-16.35/+16.50$）；$(+0.2,0)$ 相对 $(+0.1,-0.1)$ 仅多 $+0.1\\,\\mathrm{V}$ 共模分量，因高 CMRR 被抑制，双端输出实测分别为 $-6.57\\,\\mathrm{V}$ 与 $-6.56\\,\\mathrm{V}$ 仅差 $10\\,\\mathrm{mV}$。',
    mnemonic: '双出单出严格二倍；双入单入差模等同。',
    pitfall: '仅在 Re1 尾且单端输出时，(+0.2, 0) 中的 +0.1 V 共模才会在集电极引入约 -50 mV 偏移。',
    tags: ['单双端', '差动'],
  },
  {
    id: 'cram-cor-05',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '实验3 · 二级结论',
    title: '1% 集电极电阻失配产生约 55 mV 静态零偏，但不等于高共模增益',
    recallPrompt: '实验 3 中 Rc1 失配 +1% 对静态输出与 V3 尾共模斜率分别有什么影响？',
    coreAnswer: '仿真中 $R_{c1}=10.1\\,\\mathrm{k}\\Omega, R_{c2}=10.0\\,\\mathrm{k}\\Omega$ 导致零输入静态偏移 $U_{od}(0)=-56.76\\,\\mathrm{mV}$（Re1 尾 $-55.34\\,\\mathrm{mV}$）；但在 $V_3$ 恒流源尾下正负 $\\pm 0.1\\,\\mathrm{V}$ 共模仅令其变动 $1\\,\\mu\\mathrm{V}$，证明静态失调可通过调零或中心差分扣除，真正衡量抗干扰的是共模变化斜率。',
    mnemonic: '零偏是直流截距，共模增益是变化斜率。',
    pitfall: '直接用单点共模输出除以 0.1 V 会把 55 mV 静态零偏误算成巨大的假共模增益。',
    tags: ['1%失配', '中心差分'],
  },
  {
    id: 'cram-cor-06',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '实验4 · 二级结论',
    title: '电压负反馈大幅拉低 Ro（强电压源），电流负反馈大幅抬高 Ro（恒流源）',
    recallPrompt: '用实验 4 两组实测与仿真数字对比电压串联与电流串联对闭环输出电阻的相反作用。',
    coreAnswer: '两级板开环输出电阻约 $1.89\\sim 1.99\\,\\mathrm{k}\\Omega$：接入跨级电压串联负反馈后降至 $146.1\\,\\Omega$（降幅 $92.25\\%$，像理想电压源）；改为跨级电流串联负反馈后跃升至 $171.1\\,\\mathrm{k}\\Omega$（提升 $86$ 倍，负载变 $3$ 倍而跨导仅漂 $1.15\\%$，像理想恒流源）。',
    mnemonic: '稳压拉低 Ro，稳流拉高 Ro；一降九成、一升八十六倍。',
    pitfall: '判断电流还是电压反馈可用输出短路法：令 $R_L\\to 0$ 后反馈电压 $u_f$ 仍存在即为电流反馈，归零即为电压反馈。',
    tags: ['输出电阻', '电压vs电流反馈'],
  },
  {
    id: 'cram-cor-07',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '实验4 · 二级结论',
    title: '浮地负载电流串联电路单端测 D 点必得 3ui（不是 2ui）',
    recallPrompt: '实验 4 电流串联拓展题中，为什么 D 点对地电压幅值是 3 倍输入而负载两端压降才是 2 倍？',
    coreAnswer: '因为反馈环强制 $\\mathrm{FB}$ 节点电压 $u_{\\mathrm{FB}}\\approx u_f\\approx u_i$，而负载 $R_L$ 浮地串接在 D 与 $\\mathrm{FB}$ 之间，故对地电位 $u_D=u_L+u_{\\mathrm{FB}}\\approx 2u_i+u_i=3u_i$（仿真 $|u_D/u_i|=3.0034$，$|u_L/u_i|=2.0024$）。',
    mnemonic: 'D 点对地多抬了一个 uf，看负载压降必做差分 uD - uFB。',
    pitfall: '实际接单端示波器探头夹在 FB 点会直接把 E1 反馈节点短接到地，彻底破坏反馈电路！',
    tags: ['浮地测量', 'CSFB'],
  },
  {
    id: 'cram-cor-08',
    category: 'corollaries',
    roi: 'S',
    chapterId: 'lab5',
    chapterLabel: '实验5 · 二级结论',
    title: '未缓冲稳压节点 UO1 带载会跌落，深度负反馈输出 UO2/UO3 带载免疫',
    recallPrompt: '对比实验 5 中 UO1 与 UO2/UO3 接入 2 kΩ 负载后的波形表现及物理根源。',
    coreAnswer: '`UO1` 是电阻 $R_3$ 与稳压管构成的开环稳压节点，并接 $2\\,\\mathrm{k}\\Omega$ 负载额外抽取 $\\pm 3\\,\\mathrm{mA}$ 使峰峰值下降 $0.13\\,\\mathrm{V}$（需重带载时应加电压跟随器）；`UO2` 与 `UO3` 均在深度电压负反馈运放输出端，$R_{of}=r_o/(1+A_{od}\\beta)\\ll 1\\,\\Omega$，接 $10\\,\\mathrm{k}\\Omega$ 直至 $1\\,\\mathrm{k}\\Omega$ 负载仍幅值稳定。',
    mnemonic: '环外稳压怕分流，环内运放稳如铁。',
    pitfall: '同时须核查运放最大输出电流（UA741 约 20–25 mA），$10\\,\\mathrm{V}/1\\,\\mathrm{k}\\Omega=10\\,\\mathrm{mA}$ 仍在安全区内。',
    tags: ['带载能力', '电压跟随器'],
  },

  // ==================== 4. 跨实验对照表 (4 张) ====================
  {
    id: 'cram-tbl-01',
    category: 'conclusions',
    roi: 'S',
    chapterId: 'general',
    chapterLabel: '总表 · 示波器耦合与激励',
    title: '五大实验电源、信号激励与示波器耦合配置总表',
    recallPrompt: '对比实验 1 至实验 5 各自的供电电压、输入信号幅频与示波器 AC/DC 耦合选择。',
    coreAnswer: '五大实验激励与测量配置一览：',
    mnemonic: '前四次交流测 AC，实验五直流搬移全 DC。',
    pitfall: '实验 5 若忘记从 AC 切换回 DC 耦合，单向方波 0–10 V 会被隔直成 ±5 V，单向三角波会变成 ±3 V。',
    table: {
      headers: ['实验', '直流电源', '交流/直流输入', '示波器耦合', '关键器件'],
      rows: [
        ['实验1 共射单管', '+12 V 单电源', '1 kHz, 80 mVpp 正弦', 'AC 耦合 + 四板斧', '9013 / 2N2222A(Zetex)'],
        ['实验2 两级阻容', '+12.02 V 校准源', '1 kHz, 25 mVpp 正弦', 'CH1/CH2 全 AC 耦合', '双 2N2222A, RL=1.8kΩ'],
        ['实验3 差动直流', '±12 V 隔离串联', '±0.1V/0.2V DC; 1kHz 150mVpp', '直流万用表 / 交流 AC', '3×9013, Rp=500Ω'],
        ['实验4 负反馈', '+12.05 V 校准源', '1 kHz, 20 mVpp 正弦', 'AC + 四板斧 + Function 精调', '双 2N2222A, RL=1993Ω'],
        ['实验5 运放波形', '±12 V 双电源', '1 kHz, ±3 V (6 Vpp) 正弦', '全通道 DC 耦合, 5V/div', '4×UA741CD, 2×1N4733A'],
      ],
    },
    tags: ['总表', 'AC/DC耦合'],
  },
  {
    id: 'cram-tbl-02',
    category: 'conclusions',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '总表 · 四种负反馈组态',
    title: '四种负反馈组态采样、比较与阻抗变化速查表',
    recallPrompt: '四种负反馈组态分别稳定什么物理量？对输入电阻和输出电阻有何定向影响？',
    coreAnswer: '按采样方式决定输出电阻与稳压/稳流目标，按比较方式决定输入电阻：',
    mnemonic: '串联升 Ri、并联降 Ri；电压降 Ro 稳电压，电流升 Ro 稳电流。',
    pitfall: '判断正负反馈须用瞬时极性法，确认反馈量削弱净输入信号。',
    table: {
      headers: ['反馈组态', '稳定对象', '输入电阻 Ri', '输出电阻 Ro', '实验实例'],
      rows: [
        ['电压串联', '输出电压 uo', '增大 (1+AF) 倍', '减小至 Ro/(1+AF)', '实验 4 原跨级 Rf-Cf 电路、实验 5 U2'],
        ['电流串联', '输出电流 iL', '增大 (1+AF) 倍', '增大 (1+AF) 倍', '实验 4 拓展题 CSFB、实验 1/2/4 Re1'],
        ['电压并联', '输出电压 uo', '减小至 Ri/(1+AF)', '减小至 Ro/(1+AF)', '实验 5 反相积分 U3 与反相加法 U4'],
        ['电流并联', '输出电流 iL', '减小至 Ri/(1+AF)', '增大 (1+AF) 倍', '电流源驱动恒流负载电路'],
      ],
    },
    tags: ['负反馈组态', '阻抗'],
  },
  {
    id: 'cram-tbl-03',
    category: 'conclusions',
    roi: 'S',
    chapterId: 'lab5',
    chapterLabel: '总表 · 实验 5 方案对比',
    title: '实验 5 三种波形变换候选方案优劣对比表',
    recallPrompt: '为什么实验 5 报告排除方案 A 和方案 B 而选定四运放方案 C？',
    coreAnswer: '三方案工程可行性对照：',
    mnemonic: '方案 A 调轨必飘、方案 B 直流饱和、方案 C 解耦稳准。',
    pitfall: '方案 B 直接把 0–10 V 单向方波送入积分器会立刻触发直流积分饱和。',
    table: {
      headers: ['候选方案', '核心思路', '主要缺陷或优势', '结论'],
      rows: [
        ['方案 A（调电源限幅）', '靠改变非对称电源轨凑 ±6V / 0–10V', '饱和压降离散温漂、破坏同板共轨、加重恢复延迟', '淘汰'],
        ['方案 B（串联单向积分）', 'UO1 -> UO2 -> 直接积分得 UO3', 'UO2 含 +5V 直流均值，送入积分器立刻饱和失效', '淘汰'],
        ['方案 C（四运放解耦）', 'U1 限幅 -> U2 搬移；U1 -> U3 积分 -> U4 搬移', '各级解耦、精度 <1%、带载稳定、完美契合 MK-3A+ZYMNX-1', '选用'],
      ],
    },
    tags: ['方案对比', '实验5'],
  },
  {
    id: 'cram-tbl-04',
    category: 'conclusions',
    roi: 'A',
    chapterId: 'general',
    chapterLabel: '总表 · 二极管挡在路规律',
    title: '实验 1/2/3/4 万用表二极管挡在路检查对照表',
    recallPrompt: '为什么在路测量 NPN 三极管时 B-E/B-C 正常约 0.7V，但 E-B 或 C-E 有时不是 OL？',
    coreAnswer: '正向 B-E 与 B-C 始终显示硅管 PN 结导通压降 $0.70\\sim 0.73\\,\\mathrm{V}$；当板载外围偏置或负载电阻与管脚形成闭合分流回路时，反接 E-B 或跨测 C-E 会显示有限读数（非管子击穿）：',
    mnemonic: '正偏 0.7V 看结好坏，在路 C-E 非 OL 是外围分流。',
    pitfall: '实验 1/3/4 的在路 C-E 读数约 1.4–2.9 V 属正常现象，不可误判三极管损坏而拆换。',
    table: {
      headers: ['实验与管型', 'B-E 正 / B-C 正', 'E-B 反 / C-B 反', '在路 C-E / E-C 说明'],
      rows: [
        ['实验1 9013 (1只)', '0.714–0.717 V', 'C-B=OL; E-B=3.23V(分流)', 'C-E=2.70V 偏置电阻分流所致'],
        ['实验2 2N2222A (2只8测)', '0.724–0.727 V', '全部 OL', '离线/高阻回路无明显分流'],
        ['实验3 9013 (3只18测)', '0.704–0.706 V', '全部 OL', 'V1/V2 C-E≈2.89V，V3 E-C≈1.39V'],
        ['实验4 2N2222A (2只12测)', '0.719–0.723 V', '全部 OL', 'C-E≈2.52–2.74V，E-C≈1.86–2.12V'],
      ],
    },
    tags: ['二极管挡', '在路测量'],
  },

  // ==================== 5. 报告写作骨架 (3 套) ====================
  {
    id: 'cram-tpl-01',
    category: 'templates',
    roi: 'S',
    chapterId: 'general',
    chapterLabel: '写作骨架 · 通用报告',
    title: '广工模电实验报告八段标准结构骨架',
    recallPrompt: '一份完整的模电实验报告应依次包含哪八个核心模块？',
    coreAnswer: '标准报告结构与核心采分要点如下：',
    mnemonic: '目的仪器原理 -> 仿真与硬件双表 -> 三方对照归因 -> 思考题与总结。',
    pitfall: '实验 4 拓展题与实验 5 综合设计题还必须补入方案对比、公式建模与失效修正段落。',
    code: `一、实验目的（逐条对应实验指导书与课件要点）
二、实验仪器设备（写明板型、型号、校准电源电压与实测负载阻值）
三、实验原理及实验内容（电路拓扑、端口约定、核心静态与动态公式）
四、Multisim 14.3 电路搭建与仿真（无交叉原理图 + 白底示波器游标图 + 汇总表）
五、硬件实验数据记录与实测波形（PN 结检查 + Q 点表 + 动态表 + 实拍示波器图）
六、数据处理与三方对照分析（理论 vs 仿真 vs 实测相对偏差 + 四维物理归因）
七、思考题与拓展设计验证（教材思考题 + 老师课堂新增题 + 仿真波形佐证）
八、实验总结（定量结论收束与实验操作收获）`,
    tags: ['报告结构', 'LaTeX模板'],
  },
  {
    id: 'cram-tpl-02',
    category: 'templates',
    roi: 'S',
    chapterId: 'lab4',
    chapterLabel: '写作骨架 · 拓展设计题',
    title: '老师指定拓展设计题「五节闭环写作模板」',
    recallPrompt: '实验 4 老师口述的电流串联拓展设计题五节写作顺序是什么？',
    coreAnswer: '严格按以下五节展开，避免“只试出结果不分析失效原因”：',
    mnemonic: '方案 -> 原理建模 -> 仿真结果 -> 假设失效与修复 -> 总结。',
    pitfall: '必须明确指出教科书简化公式哪几条前提不成立，并给出初版与修正版两组对比数据。',
    code: `1. 电路方案：断开原支路，说明 RL 浮地接法、反馈回送节点及 Q 点不变证明
2. 设计原理：画小信号建模，推导精确跨导 Agf、闭环增益 Auf 与简化公式隐含前提
3. 结果分析：展示输入 ui 与负载差压 uL=uD-uFB 波形、实测比值及变载/短路/开路表
4. 问题及解决方法：诊断初版偏差来源（深度负反馈不足 + ie1 不可忽略），说明 Ce2 上移与 Re1 微调
5. 总结讨论：量化闭环输出电阻提升倍数，指明单端测 D 点误得 3ui 的工程测量要点`,
    tags: ['拓展题模板', '实验4'],
  },
  {
    id: 'cram-tpl-03',
    category: 'templates',
    roi: 'A',
    chapterId: 'general',
    chapterLabel: '写作骨架 · 误差归因',
    title: '理论、仿真与硬件实测误差「四维归因模板」',
    recallPrompt: '写实验报告的误差分析段时，应从哪四个维度组织才既专业又贴合数据？',
    coreAnswer: '拒绝空话套话，每项偏差必须对应真实数据：',
    mnemonic: '器件公差 -> 模型差异 -> 仪器量化与分压 -> 反馈与寄生效应。',
    pitfall: '不要把原理性偏差（如忽略 2.2 kΩ 反馈网络负载效应的 +7.6% 偏差）笼统归咎于“仪器误差”。',
    code: `1. 元件阻值公差与供电微偏：如 RL 实测 1993 Ω（-0.35%）、VCC=12.02/12.05 V 引起 ICQ 与 IEQ 微差
2. 有源器件模型差异：如硬件 9013 与仿真 2N2222A 的 β、r_be 与 V_AF 差异（开环明显、闭环收敛）
3. 仪器内阻与量化分辨力：如 AFG 50Ω 与 Rb1=510Ω 分压、万用表 0.01V 末位量化、小信号垂直量化
4. 理想模型假设偏离：如反馈网络 2.2kΩ 负载效应、UA741 有限压摆率 0.5V/μs 与饱和恢复延迟`,
    tags: ['误差分析', '报告撰写'],
  },

  // ==================== 6. 现场排错套路 (4 套) ====================
  {
    id: 'cram-play-01',
    category: 'playbooks',
    roi: 'S',
    chapterId: 'lab1',
    chapterLabel: '排错 · 信号源与示波器',
    title: '示波器无波形或波形幅值不随旋钮变化的快速定位',
    recallPrompt: '实验 1 调试中出现调信号发生器 CH1 旋钮但示波器波形毫无变化，最常见原因是什么？',
    coreAnswer: '第一步核对物理接线端口是否插在 **OUT2** 却在面板调节 **CH1**（实验 1 实测日志真实踩坑）；第二步确认通道 **Output Enable** 亮灯开启；第三步核查函数源高阻挡与示波器地线夹是否接至实验板 GND。',
    mnemonic: '一查物理口对不对通道，二查 Output 灯亮不亮，三查共地。',
    pitfall: '测完 Q 点后如果忘记拔掉“交流输入端对地短路线”，也会导致示波器完全无交流输出。',
    tags: ['排错', 'AFG1022'],
  },
  {
    id: 'cram-play-02',
    category: 'playbooks',
    roi: 'S',
    chapterId: 'lab3',
    chapterLabel: '排错 · 差动调零与读数漂移',
    title: '实验 3 调零跳动大或共模读数异常的排查步骤',
    recallPrompt: '实验 3 跨测 Uod 调零时数值乱跳、或共模输出高达几百毫伏如何排查？',
    coreAnswer: '（1）若读数随手碰晃动，立即把金色头导线换成银色头导线并核查电源共地孔位；（2）若两管均截止（UC≈+12 V），检查互斥尾部跳线是否忘了接通 $R_{e1}$ 或 $V_3$ 之一；（3）若共模输出达数百毫伏，立即改为单台直流源“一拖二”同步接两基极。',
    mnemonic: '跳字换银线，截止查尾部，共模大改一拖二。',
    pitfall: '绝不能把 $R_{e1}$ 和 $V_3$ 同时接通，两种尾部结构必须互斥二选一。',
    tags: ['排错', '差动调零'],
  },
  {
    id: 'cram-play-03',
    category: 'playbooks',
    roi: 'S',
    chapterId: 'lab5',
    chapterLabel: '排错 · 实验 5 逐级验收与调零',
    title: '实验 5 六学时课堂逐级通电验收与 RP1/RP2 微调顺序',
    recallPrompt: '实验 5 课堂上如何按顺序逐级搭接四片 UA741CD，并用 RP2 和 RP1 把三角波调准？',
    coreAnswer: '（1）断电插 4 片 `UA741CD` 核对缺口，上电确认 `MK-3A` 红绿灯亮、板端 $\\pm 12.00\\,\\mathrm{V}$；（2）示波器全通道设 **DC 耦合、5 V/div、零点居中**；（3）先验 U1 得对称 $\\pm 6.0\\,\\mathrm{V}$ 同相方波，再验 U2 得 $0\\sim +10.0\\,\\mathrm{V}$ 同相方波，再验 U3 得对称 $\\pm 3.0\\,\\mathrm{V}$ 三角波，最后接 U4；（4）级联后先旋 `RP2` 调积分电阻至约 $4.8\\,\\mathrm{k}\\Omega$ 使 `UO3` 峰峰值准为 $6.0\\,\\mathrm{V}$，再旋 `RP1` 调偏置电阻至约 $40\\sim 41\\,\\mathrm{k}\\Omega$ 使谷值贴合 $0.00\\,\\mathrm{V}$ 基准线。',
    mnemonic: '核供电 -> DC 耦合 -> 逐级验收 -> 先 RP2 定峰峰，后 RP1 贴零线。',
    pitfall: '两只 1N4733A 必须反向串联（阴极对阴极或阳极对阳极）；若同向串联则会呈现正负严重不对称的 +1.4 V / -10.2 V 削波。',
    corpusId: 'rep-lab5-020',
    topicId: 'topic-lab5-waveform',
    tags: ['排错', '实验5', 'RP1/RP2'],
  },
];

export const ALL_CRAM_ITEMS: CramItem[] = [...MANUAL_CRAM_ITEMS, ...FORMULA_CRAM_ITEMS];
