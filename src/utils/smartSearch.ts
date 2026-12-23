const SYNONYM_MAP: Record<string, string[]> = {
  共射: ['共射单管', '分压偏置', '9013', '2n2222a'],
  q点: ['静态工作点', 'ubq', 'ucq', 'ueq', 'uceq'],
  静点: ['静态工作点', 'q点'],
  旁路: ['旁路电容', 'ce', '100uf', '47uf'],
  失真: ['饱和失真', '截止失真', '削顶', '削底'],
  四板斧: ['hf reject', 'average 256', '触发', '示波器'],
  两级: ['两级阻容耦合', '阻容耦合', '级间加载'],
  差动: ['差动直流放大', '差分', 'cmrr', '恒流源'],
  共模: ['共模抑制比', 'cmrr', '一拖二', '中心差分'],
  cmrr: ['共模抑制比', '差模', '共模'],
  负反馈: ['电压串联', '电流串联', '反馈深度', 'fuu'],
  电压串联: ['vsfb', 'rf', 'cf', '输出电阻降低'],
  电流串联: ['csfb', '浮地', '970', '171.1'],
  运放: ['ua741cd', '波形变换', '过零比较', '积分器'],
  积分: ['实用积分器', '三角波', '100nf', 'r10'],
  限幅: ['稳压管', '1n4733a', '5.1v', '双向限幅'],
  压摆率: ['slew rate', 'sr', '0.5v/us', '边沿'],
  调零: ['rp', 'uod', '5mv', '静态零偏'],
  输入电阻: ['ri', '串联电阻法', '5.1k'],
  输出电阻: ['ro', '归一化', '带载', '1993'],
  multisim: ['仿真', 'ms14', 'xsc1', '原理图'],
};

const SHORT_SHORTHAND_KEYS = new Set(['共射', '静点', '旁路', '两级', '差动', '运放', '限幅', '调零']);

const FALSE_COMPOUND_GUARD: Record<string, RegExp> = {};

const PINYIN_INITIALS: Record<string, string[]> = {
  jtg: ['静态工作点'],
  gzd: ['静态工作点'],
  pldr: ['旁路电容'],
  bhsz: ['饱和失真'],
  jzsz: ['截止失真'],
  sbf: ['四板斧'],
  zroh: ['阻容耦合'],
  cdfd: ['差动直流放大'],
  gmyzb: ['共模抑制比'],
  hly: ['恒流源'],
  ffk: ['负反馈'],
  dycl: ['电压串联'],
  dlcl: ['电流串联'],
  yf: ['集成运放'],
  bxbh: ['波形变换'],
  jf: ['实用积分器'],
  glbj: ['过零比较器'],
  ybl: ['压摆率'],
  srdz: ['输入电阻'],
  scdz: ['输出电阻'],
};

const FUZZY_ASCII_TERMS = [
  'multisim',
  'ua741cd',
  '2n2222a',
  '1n4733a',
  'afg1022',
  'tbs1102c',
  'cmrr',
  'csfb',
  'vsfb',
  'zener',
  'slew',
  'opamp',
  'qpoint',
  'average',
  'reject',
  'trigger',
];

function editDistanceAtMostOne(a: string, b: string): boolean {
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  let j = 0;
  let diffs = 0;
  while (i < a.length && j < b.length) {
    if (a[i] === b[j]) {
      i += 1;
      j += 1;
    } else {
      diffs += 1;
      if (diffs > 1) return false;
      if (a.length > b.length) i += 1;
      else if (b.length > a.length) j += 1;
      else {
        i += 1;
        j += 1;
      }
    }
  }
  return diffs + (a.length - i) + (b.length - j) <= 1;
}

export interface ExpandedQuery {
  raw: string;
  terms: string[];
  expandedAliases: string[];
  /** True when raw is a short shorthand (e.g. 快排) whose expanded terms should outrank raw */
  isShortAlias: boolean;
  /** True when user opted into 「仅搜原词」 */
  exactOnly: boolean;
  /** Potential aliases that would apply if exactOnly were off */
  availableAliases: string[];
}

export function expandSearchQuery(
  rawQuery: string,
  options?: { exactOnly?: boolean },
): ExpandedQuery {
  const raw = rawQuery.trim().toLowerCase();
  const exactOnly = Boolean(options?.exactOnly);
  if (!raw) {
    return {
      raw: '',
      terms: [],
      expandedAliases: [],
      isShortAlias: false,
      exactOnly,
      availableAliases: [],
    };
  }

  const available = new Set<string>();
  const addAvailable = (val: string) => {
    const low = val.toLowerCase();
    if (low !== raw) available.add(val);
  };

  if (SYNONYM_MAP[raw]) SYNONYM_MAP[raw].forEach(addAvailable);
  if (PINYIN_INITIALS[raw]) PINYIN_INITIALS[raw].forEach(addAvailable);
  if (/^[a-z]{4,}$/.test(raw)) {
    for (const candidate of FUZZY_ASCII_TERMS) {
      if (candidate !== raw && editDistanceAtMostOne(raw, candidate)) {
        addAvailable(candidate);
        if (SYNONYM_MAP[candidate]) SYNONYM_MAP[candidate].forEach(addAvailable);
      }
    }
  }

  const availableAliases = Array.from(available);
  const isShortAlias = !exactOnly && SHORT_SHORTHAND_KEYS.has(raw) && availableAliases.length > 0;

  if (exactOnly) {
    return {
      raw,
      terms: [raw],
      expandedAliases: [],
      isShortAlias: false,
      exactOnly: true,
      availableAliases,
    };
  }

  const terms: string[] = [];
  if (isShortAlias) {
    // For short aliases (e.g. 快排), prioritize full expanded terms first
    availableAliases.forEach((a) => terms.push(a.toLowerCase()));
    terms.push(raw);
  } else {
    terms.push(raw);
    availableAliases.forEach((a) => terms.push(a.toLowerCase()));
  }

  return {
    raw,
    terms: Array.from(new Set(terms)),
    expandedAliases: availableAliases,
    isShortAlias,
    exactOnly: false,
    availableAliases,
  };
}

function matchesStandaloneShort(lowHaystack: string, shortTerm: string): boolean {
  if (!lowHaystack.includes(shortTerm)) return false;
  const guard = FALSE_COMPOUND_GUARD[shortTerm];
  if (!guard) return true;
  // Remove false compound occurrences (like 加快排序) and check if any real occurrence remains
  const cleaned = lowHaystack.replace(new RegExp(guard.source, 'g'), ' ');
  return cleaned.includes(shortTerm);
}

/**
 * Returns relevance tier:
 * 3 = highest priority match (expanded canonical terms for short aliases, or exact raw for standard queries)
 * 2 = standalone short alias match
 * 1 = secondary synonym match
 * 0 = no match
 */
export function scoreSmartText(haystack: string, expanded: ExpandedQuery): number {
  if (expanded.terms.length === 0) return 3;
  const low = haystack.toLowerCase();

  if (expanded.exactOnly) {
    return low.includes(expanded.raw) ? 3 : 0;
  }

  if (expanded.isShortAlias) {
    // Check primary expanded term(s) first (e.g. 快速排序, quicksort)
    const primary = expanded.expandedAliases[0]?.toLowerCase();
    if (primary && low.includes(primary)) return 3;
    for (let i = 1; i < expanded.expandedAliases.length; i += 1) {
      if (low.includes(expanded.expandedAliases[i].toLowerCase())) return 2;
    }
    // Only match the raw 2-char shorthand as a standalone term (never 加快排序)
    if (matchesStandaloneShort(low, expanded.raw)) return 2;
    return 0;
  }

  // Standard query (e.g. KMP, BST, 哈夫曼): exact raw hit ranks #1
  if (expanded.raw && low.includes(expanded.raw)) return 3;
  for (const a of expanded.expandedAliases) {
    if (low.includes(a.toLowerCase())) return 1;
  }
  return 0;
}

export function matchesSmartText(haystack: string, expanded: ExpandedQuery): boolean {
  return scoreSmartText(haystack, expanded) > 0;
}

export function pickHighlightTerm(haystack: string, expanded: ExpandedQuery): string | undefined {
  if (expanded.terms.length === 0) return undefined;
  const low = haystack.toLowerCase();
  if (expanded.exactOnly) return low.includes(expanded.raw) ? expanded.raw : undefined;

  if (expanded.isShortAlias) {
    for (const a of expanded.expandedAliases) {
      const al = a.toLowerCase();
      if (low.includes(al)) return a;
    }
    if (matchesStandaloneShort(low, expanded.raw)) return expanded.raw;
    return undefined;
  }

  if (expanded.raw && low.includes(expanded.raw)) return expanded.raw;
  for (const a of expanded.expandedAliases) {
    if (low.includes(a.toLowerCase())) return a;
  }
  return undefined;
}
