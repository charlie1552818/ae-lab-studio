import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import katex from 'katex';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, '..');

function escapeHtml(s) {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

// Mirror of src/utils/autoLatex.ts for build-time static pre-rendering on Home
const PROTECT_BEFORE_MATH = [
  String.raw`https?:\/\/\S+`,
  String.raw`[A-Za-z0-9_-]+\.(?:pptx?|pdf|docx?|png|jpe?g|svg|json|woff2?|ttf|css|tsx?|js|ms14|tex|csv|md|txt|zip|ps1)\b`,
  String.raw`0x[0-9A-Fa-f]+`,
  String.raw`\bv\d+(?:\.\d+)+`,
  String.raw`(?:Lab|lab|LAB|Ch|ch|CH)\d+(?:\s*[–\-~]\s*\d+)?`,
  String.raw`(?:2N2222A|9013|UA741CD|uA741|LM324|1N4733A|MK-3A|ZYMNX-1|AFG1022|TBS1102C|XSC\d|OUT\d|CH\d|UO\d|UMID|RP\d|DZ\d|VCC|VEE|GND|AC|DC|HF|OL|CMRR|SR|ESR|NPN|PNP|BJT|CSFB|VSFB)\b`,
  String.raw`\b\d+(?:\.\d+)?\s*(?:mVpp|Vpp|mVpk|Vpk|mV|kV|V|mA|uA|μA|A|kΩ|MΩ|Ω|uF|μF|nF|pF|kHz|MHz|Hz|ms|us|μs|ns|dB|kS\/s)\b`,
  String.raw`\b[PpSsQqTt]\d+(?:\s*[–\-~]\s*[PpSsQqTt]?\d+)?\b`,
  String.raw`¶\d+(?:\s*[–\-~]\s*¶?\d+)?`,
  String.raw`20\d{2}\s*[–\-]\s*(?:20\d{2}|\d{1,2}(?:-\d{1,2})?)`,
  String.raw`\b(?:19|20)\d{2}\b`,
  String.raw`\b\d+\.\d+(?:\.\d+)+\b`,
  String.raw`(?:性质|定理|习题|表|图|例)\s*\d+\s*[-–]\s*\d+`,
  String.raw`(?<![0-9A-Za-z])\d+\s*[–~]\s*\d+(?![0-9A-Za-z])`,
  String.raw`C\+\+`,
  String.raw`C\s*语言`,
  String.raw`B\+?\s*树`,
  String.raw`2-3\s*树`,
  String.raw`[01]-based`,
  String.raw`Top-K`,
  String.raw`Ctrl(?:\s*\+?\s*[A-Za-z])?`,
  String.raw`⌘\s*[A-Za-z]`,
  String.raw`\bA4\b`,
].join('|');

const MATH_HIGH_PRIORITY = [
  String.raw`\b[OΩΘ]\(\s*[0-9A-Za-z²³⁴⁵⁶⁷⁸⁹\^_+\-*/·×.\s!]+\s*\)`,
  String.raw`(?<![A-Za-z0-9_])(?:log[₂_]?2\s*[A-Za-z0-9]+|[A-Za-z0-9]+(?:\^(?:\([^)]+\)|\{[^}]+\}|[A-Za-z0-9.]+)|[²³⁴⁵⁶⁷⁸⁹]+))`,
  String.raw`(?<![A-Za-z0-9_])(?:[0-9]+[A-Za-z]|[0-9]+|[A-Za-z](?:[0-9]|_[0-9A-Za-z])?)(?:\s*[×÷≤≥≠=<>]\s*(?:[0-9]+[A-Za-z]|[0-9]+(?:\.[0-9]+)?|[A-Za-z](?:[0-9]|_[0-9A-Za-z])?))+`,
  String.raw`(?<![A-Za-z0-9_])(?:[0-9]*[A-Za-z][0-9]?)(?:\s*[+\-*/]\s*(?:[0-9]*[A-Za-z][0-9]?|[0-9]+))+(?![A-Za-z0-9_])`,
].join('|');

const PROTECT_WORDS = String.raw`\b[A-Za-z]{2,}[A-Za-z0-9_]*\b`;

const MATH_ATOMIC = [
  String.raw`(?<![A-Za-z0-9_])[avnwleuc][0-9](?![A-Za-z0-9_])`,
  String.raw`(?<![A-Za-z0-9_/])(?:[0-9]+|[A-Za-z])\/(?:[0-9]+|[A-Za-z])(?![A-Za-z0-9_/])`,
  String.raw`(?<![A-Za-z0-9_])[A-Za-z](?![A-Za-z0-9_卷站])`,
  String.raw`(?<![A-Za-z0-9_.])\d+(?:\.\d+)?(?![A-Za-z0-9_.])`,
].join('|');

const AUTO_MATH_RE = new RegExp(
  `(${PROTECT_BEFORE_MATH})|(${MATH_HIGH_PRIORITY})|(${PROTECT_WORDS})|(${MATH_ATOMIC})`,
  'g',
);

function normalizeToLatex(raw) {
  let s = raw.trim();
  const supMap = { '²': '^2', '³': '^3', '⁴': '^4', '⁵': '^5', '⁶': '^6', '⁷': '^7', '⁸': '^8', '⁹': '^9' };
  s = s.replace(/[²³⁴⁵⁶⁷⁸⁹]/g, (ch) => supMap[ch] ?? ch);
  s = s
    .replace(/×/g, ' \\times ')
    .replace(/÷/g, ' \\div ')
    .replace(/≤/g, ' \\le ')
    .replace(/≥/g, ' \\ge ')
    .replace(/≠/g, ' \\neq ')
    .replace(/·/g, ' \\cdot ');
  s = s.replace(/\blog[₂_]?2\s*([A-Za-z0-9]+)/g, '\\log_2 $1');
  s = s.replace(/\blog\s+([A-Za-z0-9]+)/g, '\\log $1');
  s = s.replace(/\^([0-9]+\.[0-9]+)/g, '^{$1}');
  s = s.replace(/\^\(([^)]+)\)/g, '^{$1}');
  s = s.replace(/(?<![A-Za-z\\])([avnwleuc])([0-9])(?![0-9A-Za-z])/g, '$1_$2');
  s = s.replace(/\*/g, ' \\cdot ');
  s = s.replace(/^Ω\(/, '\\Omega(').replace(/^Θ\(/, '\\Theta(');
  return s.replace(/\s{2,}/g, ' ').trim();
}

function renderPlainAutoMath(plain) {
  if (!plain || !/[0-9A-Za-z²³≤≥≠×÷]/.test(plain)) return escapeHtml(plain);
  let out = '';
  let last = 0;
  AUTO_MATH_RE.lastIndex = 0;
  let m;
  while ((m = AUTO_MATH_RE.exec(plain)) !== null) {
    if (m.index > last) out += escapeHtml(plain.slice(last, m.index));
    if (m[1] !== undefined || m[3] !== undefined) {
      out += escapeHtml(m[1] ?? m[3]);
    } else {
      const raw = m[2] ?? m[4] ?? '';
      const nextCh = plain[AUTO_MATH_RE.lastIndex] ?? '';
      const prevCh = m.index > 0 ? plain[m.index - 1] : '';
      if (/^[A-Za-z]$/.test(raw) && (nextCh === '.' || nextCh === ')' || nextCh === '、' || prevCh === '(')) {
        out += escapeHtml(raw);
      } else {
        const html = katex.renderToString(normalizeToLatex(raw), {
          displayMode: false,
          throwOnError: false,
          strict: false,
        });
        out += `<span class="katex-inline-wrap">${html}</span>`;
      }
    }
    last = AUTO_MATH_RE.lastIndex;
  }
  if (last < plain.length) out += escapeHtml(plain.slice(last));
  return out;
}

function renderInlineToHtml(text) {
  const tokenRe = /(\$\$[^$]+\$\$|\$[^$\n]+\$|\*\*[^*]+\*\*|`[^`]+`|\*[^*\n]+\*)/g;
  let out = '';
  let last = 0;
  let m;
  while ((m = tokenRe.exec(text)) !== null) {
    if (m.index > last) out += renderPlainAutoMath(text.slice(last, m.index));
    const tok = m[0];
    if (tok.startsWith('$$') && tok.endsWith('$$')) {
      const expr = tok.slice(2, -2).trim();
      const html = katex.renderToString(expr, { displayMode: true, throwOnError: false, strict: false });
      out += `<span class="katex-display-wrap">${html}</span>`;
    } else if (tok.startsWith('$') && tok.endsWith('$')) {
      const expr = tok.slice(1, -1).trim();
      const html = katex.renderToString(expr, { displayMode: false, throwOnError: false, strict: false });
      out += `<span class="katex-inline-wrap">${html}</span>`;
    } else if (tok.startsWith('**') && tok.endsWith('**')) {
      out += `<strong>${renderInlineToHtml(tok.slice(2, -2))}</strong>`;
    } else if (tok.startsWith('*') && tok.endsWith('*')) {
      out += `<em>${renderInlineToHtml(tok.slice(1, -1))}</em>`;
    } else if (tok.startsWith('`') && tok.endsWith('`')) {
      out += `<code class="inline-code">${escapeHtml(tok.slice(1, -1))}</code>`;
    }
    last = m.index + tok.length;
  }
  if (last < text.length) out += renderPlainAutoMath(text.slice(last));
  return out;
}

// 1. Pre-render home page chapter blueprints & two cheat-sheet tables to static KaTeX HTML (zero runtime KaTeX JS on Home!)
const blueprints = JSON.parse(
  fs.readFileSync(path.join(root, 'src', 'data', 'blueprintSource.json'), 'utf-8'),
);

const renderedBlueprints = blueprints.map((bp) => ({
  chapterId: bp.chapterId,
  layerTag: bp.layerTag,
  sectionsHtml: bp.sections.map(renderInlineToHtml),
  formulasHtml: bp.formulas.map(renderInlineToHtml),
  examTrapsHtml: renderInlineToHtml(bp.examTraps),
  pptFile: bp.pptFile,
  textbookDoc: bp.textbookDoc,
}));

const STRUCTURE_COMPARE_SRC = [
  {
    struct: '实验1 · 共射单管放大',
    relation: '分压偏置 + 分段射极 $R_{e1}/R_{e2}$',
    storage: '实物 `9013` / 仿真 `2N2222A(Zetex)`',
    access: '空载 $A_u=-18.785$（仿真 $-20.314$）',
    mutate: '$R_i=5.90\\,\\mathrm{k}\\Omega$ · $R_o=2.15\\,\\mathrm{k}\\Omega$',
    examUse: '$C_E$ 接断公式证明、失真仿真、四板斧',
  },
  {
    struct: '实验2 · 两级阻容耦合',
    relation: '双级共射 + $C_1/C_2/C_3$ 隔直',
    storage: '双 `2N2222A` · $V_{CC}=12.02\\,\\mathrm{V}$',
    access: '空载 $A_u=+101.52$（带载 $1.8\\,\\mathrm{k}\\Omega$ 为 $+49.28$）',
    mutate: '前级低流高阻 · 末级中点大摆幅',
    examUse: '级间加载 $R_{c1}\\parallel R_{i2}$、$E_1$-GND 1.5 倍改进',
  },
  {
    struct: '实验3 · 差动直流放大',
    relation: '对称差分对 + $R_{e1}$ / $V_3$ 恒流源尾',
    storage: '三只 `9013` · $\\pm 12\\,\\mathrm{V}$ 串联电源',
    access: '双端 $A_d=-32.78$ · 交流单端 $-16.63$',
    mutate: '$V_3$ 单端 CMRR $81.4\\,\\mathrm{dB}$ 胜 $R_{e1}$ 350 倍',
    examUse: '直流调零 $\\le 5\\,\\mathrm{mV}$、一拖二共模、1% 失配',
  },
  {
    struct: '实验4 · 负反馈放大电路',
    relation: '跨级 $R_f=2\\,\\mathrm{k}\\Omega, C_f=10\\,\\mu\\mathrm{F}$',
    storage: '双 `2N2222A` · 实测 $R_L=1993\\,\\Omega$',
    access: '开环 $99.41$ 降至闭环 $9.20$，保持率 $93.2\\%$',
    mutate: '$R_o$ 由 $1887\\,\\Omega$ 降至 $146\\,\\Omega$（降 $92.3\\%$）',
    examUse: '$2.2\\,\\mathrm{k}\\Omega$ 反馈负载修正、CSFB 2 倍拓展',
  },
  {
    struct: '实验5 · 运放波形变换',
    relation: '比较限幅 + 同相搬移 + 实用积分 + 反相搬移',
    storage: '4 片 `UA741CD` + 双向 `1N4733A` $5.1\\,\\mathrm{V}$',
    access: '`UO1` $\\pm 6\\,\\mathrm{V}$ · `UO2` $0\\sim 10\\,\\mathrm{V}$ · `UO3` $0\\sim 6\\,\\mathrm{V}$',
    mutate: '级联误差均 $<1\\%$，带 $1\\,\\mathrm{k}\\Omega$ 载稳定',
    examUse: '压摆率微调 $R_8/R_{12}$、$R_3$ 失效、思考题两问',
  },
];

const SORT_COMPARE_SRC = [
  { name: '电压串联负反馈', avg: '稳定输出电压 $u_o$', best: '增大 $(1+AF)$ 倍', worst: '减小至 $R_o/(1+AF)$', space: '实验4 原电路', stable: '强带载', note: '输入端串联比较，输出端并联采样' },
  { name: '电流串联负反馈', avg: '稳定输出电流 $i_L$', best: '增大 $(1+AF)$ 倍', worst: '增大 $(1+AF)$ 倍', space: '实验4 拓展题 / $R_{e1}$', stable: '恒流源', note: '负载 $R_L$ 浮地串入反馈，$R_{of}=171.1\\,\\mathrm{k}\\Omega$' },
  { name: '电压并联负反馈', avg: '稳定输出电压 $u_o$', best: '减小至 $R_i/(1+AF)$', worst: '减小至 $R_o/(1+AF)$', space: '实验5 反相积分/加法', stable: '虚地端', note: '运放反相端呈虚地，输入电阻等于 $R_8$ 或 $R_{11}$' },
  { name: '电流并联负反馈', avg: '稳定输出电流 $i_L$', best: '减小至 $R_i/(1+AF)$', worst: '增大 $(1+AF)$ 倍', space: '电流放大器', stable: '流控流', note: '适合电流源激励驱动低阻电流负载' },
  { name: '同相过零比较限幅', avg: '正弦波变双向方波', best: '极高输入电阻', worst: '取决于 $R_3\\parallel r_z$', space: '实验5 第一级 U1', stable: '开环非线性', note: '未缓冲节点带重负载需后加电压跟随器' },
  { name: '同相求和电平搬移', avg: '双向方波变 $0\\sim 10\\,\\mathrm{V}$', best: '$R_4\\parallel R_5=13.3\\,\\mathrm{k}\\Omega$', worst: '$\\ll 1\\,\\Omega$（深度反馈）', space: '实验5 第二级 U2', stable: '同相线性', note: '利用系统 $+12\\,\\mathrm{V}$ 轨安全共地搬移' },
  { name: '实用反相积分+搬移', avg: '双向方波变 $0\\sim 6\\,\\mathrm{V}$ 三角波', best: '虚地输入 $R_8=4.8\\,\\mathrm{k}\\Omega$', worst: '$\\ll 1\\,\\Omega$（U4 输出）', space: '实验5 第三级 U3/U4', stable: '直流稳态', note: '$R_{10}=51\\,\\mathrm{k}\\Omega$ 并联防偏置积分饱和' },
];

const renderedStructureRows = STRUCTURE_COMPARE_SRC.map((r) => ({
  struct: r.struct,
  relationHtml: renderInlineToHtml(r.relation),
  storageHtml: renderInlineToHtml(r.storage),
  accessHtml: renderInlineToHtml(r.access),
  mutateHtml: renderInlineToHtml(r.mutate),
  examUseHtml: renderInlineToHtml(r.examUse),
}));

const renderedSortRows = SORT_COMPARE_SRC.map((r) => ({
  name: r.name,
  avgHtml: renderInlineToHtml(r.avg),
  bestHtml: renderInlineToHtml(r.best),
  worstHtml: renderInlineToHtml(r.worst),
  spaceHtml: renderInlineToHtml(r.space),
  stable: r.stable,
  noteHtml: renderInlineToHtml(r.note),
}));

const bpOut = `/* AUTO-GENERATED by scripts/prerender_static.mjs — DO NOT EDIT BY HAND */
export interface RenderedChapterBlueprint {
  chapterId: string;
  layerTag: string;
  sectionsHtml: string[];
  formulasHtml: string[];
  examTrapsHtml: string;
  pptFile: string;
  textbookDoc: string;
}

export interface RenderedStructureRow {
  struct: string;
  relationHtml: string;
  storageHtml: string;
  accessHtml: string;
  mutateHtml: string;
  examUseHtml: string;
}

export interface RenderedSortRow {
  name: string;
  avgHtml: string;
  bestHtml: string;
  worstHtml: string;
  spaceHtml: string;
  stable: string;
  noteHtml: string;
}

export const RENDERED_CHAPTER_BLUEPRINTS: RenderedChapterBlueprint[] = ${JSON.stringify(renderedBlueprints, null, 2)};

export const RENDERED_STRUCTURE_COMPARE_ROWS: RenderedStructureRow[] = ${JSON.stringify(renderedStructureRows, null, 2)};

export const RENDERED_SORT_COMPARE_ROWS: RenderedSortRow[] = ${JSON.stringify(renderedSortRows, null, 2)};
`;
fs.writeFileSync(path.join(root, 'src', 'data', 'blueprintHtml.generated.ts'), bpOut, 'utf-8');

// 2. Build lightweight ~3KB studyIndex so Home & App shell don't eagerly load full studyData.json
const studyData = JSON.parse(
  fs.readFileSync(path.join(root, 'src', 'data', 'studyData.json'), 'utf-8'),
);

const studyIndex = {
  meta: studyData.meta,
  chapters: studyData.chapters,
  cardIndex: studyData.knowledgeCards.map((c) => ({
    id: c.id,
    chapterId: c.chapterId,
    title: c.title,
    syllabusTag: c.syllabusTag,
    anchorCount: c.anchors.length,
    searchText: `${c.title} ${c.syllabusTag} ${c.pptPriority.points.join(' ')}`.slice(0, 260),
  })),
  problemIndex: studyData.problems.map((p) => ({
    id: p.id,
    chapterId: p.chapterId,
    title: p.title,
    sourceBadge: p.sourceBadge,
    typeLabel: p.typeLabel,
    searchText: `${p.title} ${p.sourceBadge} ${p.typeLabel}`.slice(0, 200),
  })),
};

const idxOut = `/* AUTO-GENERATED by scripts/prerender_static.mjs — DO NOT EDIT BY HAND */
import type { Chapter, StudyData } from '../types';

export interface StudyCardSummary {
  id: string;
  chapterId: string;
  title: string;
  syllabusTag: string;
  anchorCount: number;
  searchText: string;
}

export interface StudyProblemSummary {
  id: string;
  chapterId: string;
  title: string;
  sourceBadge: string;
  typeLabel: string;
  searchText: string;
}

export interface StudyIndex {
  meta: StudyData['meta'];
  chapters: Chapter[];
  cardIndex: StudyCardSummary[];
  problemIndex: StudyProblemSummary[];
}

export const STUDY_INDEX: StudyIndex = ${JSON.stringify(studyIndex, null, 2)};
`;
fs.writeFileSync(path.join(root, 'src', 'data', 'studyIndex.generated.ts'), idxOut, 'utf-8');

console.log(
  `Pre-rendered ${renderedBlueprints.length} blueprints + 2 KaTeX cheat-sheet tables (${Buffer.byteLength(bpOut)} B) & studyIndex (${Buffer.byteLength(idxOut)} B).`,
);
