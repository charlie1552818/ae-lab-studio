import type { MockQuestion } from '../types';

export interface DsKnowledgeNode {
  id: string;
  chapterId: 'lab1' | 'lab2' | 'lab3' | 'lab4' | 'lab5' | 'general';
  label: string;
  patterns: RegExp[];
  coreKeywords: string[];
  sectionHints: string[];
}

/**
 * 模拟电子技术实验（实验 1–5）精细知识点分类引擎（共 22 个核心节点）
 */
export const DS_KNOWLEDGE_TAXONOMY: readonly DsKnowledgeNode[] = [
  // ---------------- 实验 1：共射单管放大电路 ----------------
  {
    id: 'lab1-qpoint-bias',
    chapterId: 'lab1',
    label: '实验1 · 分压偏置与静态工作点',
    patterns: [/(分压偏置|戴维南|9013|2N2222A|Zetex|二极管挡|在路测量|静态工作点|UBQ|UCQ|UEQ|UBEQ|UCEQ)/i],
    coreKeywords: ['分压偏置', '静态工作点', '9013', '2N2222A', '二极管挡', '戴维南'],
    sectionHints: ['3.1', '3.2', '5.1'],
  },
  {
    id: 'lab1-ce-bypass',
    chapterId: 'lab1',
    label: '实验1 · 旁路电容 CE 对三大指标影响',
    patterns: [/(旁路电容|C_E|CE断开|断开.*CE|1\.5\s*V|100\s*μ?F|47\s*μ?F|Re1.*Re2|局部.*负反馈)/i],
    coreKeywords: ['旁路电容', 'CE', '1.5V', 'Re1', 'Re2'],
    sectionHints: ['4.2', '6', '7'],
  },
  {
    id: 'lab1-ri-ro-method',
    chapterId: 'lab1',
    label: '实验1 · 串联电阻法测 Ri 与归一化测 Ro',
    patterns: [/(串联电阻法|输入电阻.*R_?i|输出电阻.*R_?o|5\.1\s*k|欧姆挡.*电容|归一化|戴维南.*输出|B点.*A点)/i],
    coreKeywords: ['输入电阻', '输出电阻', '串联电阻法', '归一化', '5.1k'],
    sectionHints: ['3.2', '4.3', '5.2'],
  },
  {
    id: 'lab1-distortion',
    chapterId: 'lab1',
    label: '实验1 · 饱和失真与截止失真',
    patterns: [/(饱和失真|截止失真|底部削平|顶部削平|22\s*kΩ|160\s*kΩ|不失真.*最大|摆幅上限)/i],
    coreKeywords: ['饱和失真', '截止失真', '底部削平', '顶部削平'],
    sectionHints: ['7'],
  },

  // ---------------- 实验 2：两级阻容耦合放大电路 ----------------
  {
    id: 'lab2-dual-qpoint',
    chapterId: 'lab2',
    label: '实验2 · 两级 Q 点差异化设计与电源校准',
    patterns: [/(差异化.*Q点|第一级.*低电流|第二级.*中点|12\.02\s*V|两级.*静态|8\s*次.*二极管|0\s*V.*偏置)/i],
    coreKeywords: ['差异化', '12.02V', '低电流', '中点偏置', '两级静态'],
    sectionHints: ['5.1', '6.1'],
  },
  {
    id: 'lab2-rc-coupling',
    chapterId: 'lab2',
    label: '实验2 · 阻容耦合优缺点、级间加载与同相输出',
    patterns: [/(阻容耦合|去掉耦合电容|级间加载|R_?i2|两级反相.*同相|交流耦合|1\.8\s*kΩ|1\.6\s*V|Cf.*Rf.*断开)/i],
    coreKeywords: ['阻容耦合', '耦合电容', '级间加载', '交流耦合', '同相'],
    sectionHints: ['3.1', '6.2', '6.3', '7'],
  },
  {
    id: 'lab2-gain-1p5x',
    chapterId: 'lab2',
    label: '实验2 · 1.5 倍增益板端合法改进设计',
    patterns: [/(1\.5\s*倍|316\s*Ω|322\s*Ω|E_?1.*GND|插孔.*并联|最大值和最小值|157\.97|4\.039)/i],
    coreKeywords: ['1.5倍', '316Ω', 'E1', '最大值和最小值', '对称无失真'],
    sectionHints: ['7'],
  },

  // ---------------- 实验 3：差动直流放大电路 ----------------
  {
    id: 'lab3-zero-power',
    chapterId: 'lab3',
    label: '实验3 · 双电源串联、直流调零与 18 组检验',
    patterns: [/(±12\s*V|串联.*双电源|调零|5\s*mV|R_?p.*500|银色头|金色头|带载校准|18\s*组)/i],
    coreKeywords: ['调零', '±12V', '5mV', '银色头', '带载校准'],
    sectionHints: ['3.1', '5.1'],
  },
  {
    id: 'lab3-tail-cmrr',
    chapterId: 'lab3',
    label: '实验3 · Re1 与 V3 恒流源尾对比及 CMRR',
    patterns: [/(恒流源.*V_?3|R_?e1.*10\s*k|动态等效内阻|共模抑制比|CMRR|中心差分|一拖二|单端共模|81\.36\s*dB|350\s*倍)/i],
    coreKeywords: ['恒流源', 'CMRR', '共模抑制比', '一拖二', '中心差分'],
    sectionHints: ['4.1', '5.2', '6'],
  },
  {
    id: 'lab3-diff-modes',
    chapterId: 'lab3',
    label: '实验3 · 单双端差模关系、1% 失配与 1kHz 交流分压',
    patterns: [/(双端输出.*单端输出|2\s*倍关系|单端输入.*双端输入|1%\s*失配|55\s*mV|50\s*Ω.*510\s*Ω|136\.6|差动.*优点|集成运放.*第一级)/i],
    coreKeywords: ['单双端', '失配', '510Ω', '136.6mV', '零点漂移'],
    sectionHints: ['4.2', '4.3', '6', '7'],
  },

  // ---------------- 实验 4：负反馈放大电路 ----------------
  {
    id: 'lab4-vsfb-theory',
    chapterId: 'lab4',
    label: '实验4 · 电压串联负反馈组态与负载效应修正',
    patterns: [/(电压串联|F_?\{?uu\}?|0\.09091|2\.2\s*kΩ.*负载效应|92\.25%|146\.1|1993\s*Ω|R_?e1.*R_?e2.*负反馈|开环增益.*极大)/i],
    coreKeywords: ['电压串联', 'Fuu', '负载效应', '92.25%', '1993Ω', '局部负反馈'],
    sectionHints: ['3.1', '3.2', '6', '7'],
  },
  {
    id: 'lab4-csfb-ext',
    chapterId: 'lab4',
    label: '实验4 · 电流串联负反馈拓展设计与假设失效诊断',
    patterns: [/(电流串联|CSFB|A_?\{?uf\}?.*2|浮地|u_?D\s*-\s*u_?\{?FB\}?|1\.637|970\s*Ω|C_?e2.*上移|171\.1\s*kΩ|前提不成立|短路.*开路判别)/i],
    coreKeywords: ['电流串联', 'CSFB', '浮地', '970Ω', '171.1kΩ', '前提不成立'],
    sectionHints: ['8'],
  },

  // ---------------- 实验 5：集成运放波形变换电路 ----------------
  {
    id: 'lab5-arch-stage1',
    chapterId: 'lab5',
    label: '实验5 · 系统架构对比与第一级过零比较双向限幅',
    patterns: [/(方案\s*[ABC]|过零比较|1N4733A|5\.1\s*V.*稳压|6\.2\s*V|双向限幅|R_?3\s*=\s*510|UA741CD|MK-3A|ZYMNX-1)/i],
    coreKeywords: ['方案C', '过零比较', '1N4733A', '双向限幅', 'UA741CD', 'R3=510Ω'],
    sectionHints: ['4', '5.1'],
  },
  {
    id: 'lab5-stage2-stage3',
    chapterId: 'lab5',
    label: '实验5 · 同相求和电平搬移与实用反相积分三角波',
    patterns: [/(同相求和|电平搬移|5\/6.*u_?\{?o1\}?|U_?\{?o2\}?.*10|实用.*积分|R_?\{?10\}?\s*=\s*51|100\s*nF|R_?8.*4\.8|反相.*搬移|RP1|RP2)/i],
    coreKeywords: ['同相求和', '电平搬移', '实用积分器', '100nF', '51kΩ', 'RP1'],
    sectionHints: ['5.2', '5.3'],
  },
  {
    id: 'lab5-cascade-load-qa',
    chapterId: 'lab5',
    label: '实验5 · 级联压摆率修正、带载特性与思考题两问',
    patterns: [/(压摆率|0\.5\s*V\/|饱和恢复|3\.3\s*kΩ|稳压失效|未缓冲.*UO1|调整电源|直接.*电压源.*抬高|硬短路|浮地.*共地)/i],
    coreKeywords: ['压摆率', '3.3kΩ', '调整电源', '电压源抬高', '硬短路', '带载'],
    sectionHints: ['6.1', '6.2', '7'],
  },

  // ---------------- 公共仪器规范与实验方法 ----------------
  {
    id: 'gen-scope-four',
    chapterId: 'general',
    label: '仪器规范 · 示波器四板斧、触发耦合与精调量程',
    patterns: [/(四板斧|HF\s*Reject|Average\s*256|AutoSet|Stop.*冻结|Function.*精调|8\.95\s*mV|TBS1102C|AFG1022|高阻挡|Output\s*Enable)/i],
    coreKeywords: ['四板斧', 'HF Reject', 'Average 256', 'Function精调', 'TBS1102C'],
    sectionHints: ['general'],
  },
  {
    id: 'gen-error-multisim',
    chapterId: 'general',
    label: '仪器规范 · 万用表隔离测阻、仿真替代与误差分析',
    patterns: [/(断电隔离|实测.*R_?L|万用表.*交流|公差|实线.*虚线|无导线交叉|相对误差|输入归一化)/i],
    coreKeywords: ['断电隔离', '误差分析', '实线虚线', 'Multisim'],
    sectionHints: ['general'],
  },
];

const NODE_BY_ID: Record<string, DsKnowledgeNode> = Object.fromEntries(
  DS_KNOWLEDGE_TAXONOMY.map((n) => [n.id, n]),
);

export interface DsClassificationProfile {
  categories: string[];
  categoryLabels: string[];
  corpusIds: Set<string>;
  sections: Set<string>;
  pptRefs: Array<{ docFile: string; slideNum: number }>;
  keywords: Set<string>;
}

const STOP_KWS = new Set(['模拟电子', '实验', '电路', '放大电路', '报告', '仿真', '实测', '测量']);

function extractTokens(raw: string): Set<string> {
  const out = new Set<string>();
  const parts = raw
    .split(/[\s,，、;；·/|()（）【】[\]]+/)
    .map((s) => s.trim().toLowerCase())
    .filter((s) => s.length >= 2 && !STOP_KWS.has(s));
  for (const p of parts) out.add(p);
  return out;
}

function normalizeSectionPrefix(sec?: string): string {
  if (!sec) return '';
  const m = sec.match(/(\d+(?:\.\d+)?)/);
  return m ? m[1] : '';
}

function isObjectiveQuestion(q: MockQuestion): boolean {
  return q.options.length > 0 && Boolean(q.answerKeys && q.answerKeys.length > 0);
}

export function classifyDsQuestion(q: MockQuestion): DsClassificationProfile {
  const hay = [
    q.stemMarkdown,
    q.options.map((o) => o.text).join(' '),
    q.answerMarkdown,
    q.searchKeyword,
    q.sourceLabel ?? '',
  ].join('\n');

  const corpusIds = new Set<string>();
  const sections = new Set<string>();
  for (const a of q.anchors ?? []) {
    if (a.corpusId) corpusIds.add(a.corpusId);
    const sp = normalizeSectionPrefix(a.section);
    if (sp) sections.add(sp);
  }
  for (const r of q.textbookRefs ?? []) {
    if (r.corpusId) corpusIds.add(r.corpusId);
  }

  const pptRefs = (q.pptAnchors ?? []).map((p) => ({
    docFile: p.docFile,
    slideNum: p.slideNum,
  }));

  const scored: Array<{ id: string; score: number }> = [];
  for (const node of DS_KNOWLEDGE_TAXONOMY) {
    let sc = 0;
    for (const pat of node.patterns) {
      if (pat.test(hay)) sc += 6;
    }
    if (q.chapterId === node.chapterId && sc > 0) sc += 4;
    const kwLower = (q.searchKeyword ?? '').toLowerCase();
    for (const ck of node.coreKeywords) {
      if (kwLower && kwLower.includes(ck.toLowerCase())) {
        sc += 3;
        break;
      }
    }
    if (sc >= 3) scored.push({ id: node.id, score: sc });
  }

  scored.sort((a, b) => b.score - a.score);
  const topScore = scored[0]?.score ?? 0;
  const categories = scored
    .filter((c, i) => i === 0 || (i < 2 && c.score >= Math.max(10, topScore - 1)))
    .map((c) => c.id);

  if (categories.length === 0) {
    const chFallback: Record<string, string> = {
      lab1: 'lab1-qpoint-bias',
      lab2: 'lab2-rc-coupling',
      lab3: 'lab3-tail-cmrr',
      lab4: 'lab4-vsfb-theory',
      lab5: 'lab5-arch-stage1',
      general: 'gen-scope-four',
    };
    const fb = chFallback[q.chapterId];
    if (fb) categories.push(fb);
  }

  const keywords = extractTokens(q.searchKeyword ?? '');
  const hayLower = hay.toLowerCase();
  for (const cid of categories) {
    const node = NODE_BY_ID[cid];
    if (!node) continue;
    for (const kw of node.coreKeywords) {
      if (hayLower.includes(kw.toLowerCase())) keywords.add(kw.toLowerCase());
    }
  }

  return {
    categories,
    categoryLabels: categories.map((id) => NODE_BY_ID[id]?.label ?? id),
    corpusIds,
    sections,
    pptRefs,
    keywords,
  };
}

export interface RelatedDsMatch {
  question: MockQuestion;
  score: number;
  reasons: string[];
}

export function findAllRelatedDsQuestions(
  missed: MockQuestion,
  allQuestions: MockQuestion[],
  excludeDedupeKeys: Set<string>,
  profileCache?: Map<string, DsClassificationProfile>,
): { triggerProfile: DsClassificationProfile; matches: RelatedDsMatch[] } {
  const getProfile = (q: MockQuestion) => {
    const cached = profileCache?.get(q.dedupeKey);
    if (cached) return cached;
    const p = classifyDsQuestion(q);
    profileCache?.set(q.dedupeKey, p);
    return p;
  };

  const triggerProfile = getProfile(missed);
  const triggerCatSet = new Set(triggerProfile.categories);
  const missedIsObj = isObjectiveQuestion(missed);
  const seen = new Set<string>(excludeDedupeKeys);
  seen.add(missed.dedupeKey);

  const matches: RelatedDsMatch[] = [];

  for (const cand of allQuestions) {
    if (seen.has(cand.dedupeKey)) continue;
    if (missedIsObj && !isObjectiveQuestion(cand)) continue;

    const cp = getProfile(cand);
    let score = 0;
    const reasons: string[] = [];

    const sharedCats = cp.categories.filter((c) => triggerCatSet.has(c));
    if (sharedCats.length > 0) {
      score += 44 * sharedCats.length;
      reasons.push(`同知识点：${sharedCats.map((id) => NODE_BY_ID[id]?.label ?? id).join(' / ')}`);
    }

    const sharedCorpus: string[] = [];
    if (cand.chapterId === missed.chapterId) {
      for (const cid of cp.corpusIds) {
        if (triggerProfile.corpusIds.has(cid)) sharedCorpus.push(cid);
      }
    }
    if (sharedCorpus.length > 0) {
      score += 36 * Math.min(3, sharedCorpus.length);
      reasons.push(`同报告/教材出处（${sharedCorpus.length} 处）`);
    }

    const sharedKws: string[] = [];
    for (const kw of cp.keywords) {
      if (triggerProfile.keywords.has(kw)) sharedKws.push(kw);
    }
    if (sharedKws.length > 0) {
      score += Math.min(24, sharedKws.length * 8);
      if (reasons.length === 0 || sharedKws.length >= 2) {
        reasons.push(`关键词交叉：${sharedKws.slice(0, 3).join(' / ')}`);
      }
    }

    const passes =
      sharedCats.length > 0 ||
      (cand.chapterId === missed.chapterId && sharedCorpus.length >= 2 && sharedKws.length >= 1);
    if (passes) {
      seen.add(cand.dedupeKey);
      const sortBonus = !missedIsObj && !isObjectiveQuestion(cand) ? 12 : 0;
      matches.push({ question: cand, score: score + sortBonus, reasons });
    }
  }

  matches.sort((a, b) => b.score - a.score);
  const finalMatches = missedIsObj ? matches.slice(0, 12) : matches.slice(0, 12);
  return { triggerProfile, matches: finalMatches };
}
