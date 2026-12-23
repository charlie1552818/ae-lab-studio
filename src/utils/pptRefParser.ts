export interface ParsedPptChip {
  docFile: string;
  slideNum: number;
  label: string;
}

const DECK_LABELS: Record<string, string> = {
  'lab1-slides.pdf': '实验1课件',
  'lab2-slides.pdf': '实验2课件',
  'lab3-slides.pdf': '实验3课件',
  'lab4-slides.pdf': '实验4课件',
  'lab5-slides.pdf': '实验5课件',
  'lab1-manual-scans.pdf': '实验1指导书',
  'lab2-manual-scans.pdf': '实验2指导书',
  'lab3-manual-scans.pdf': '实验3指导书',
  'lab4-manual-scans.pdf': '实验4指导书',
};

const CHAPTER_TO_DECK: Record<string, string> = {
  lab1: 'lab1-slides.pdf',
  lab2: 'lab2-slides.pdf',
  lab3: 'lab3-slides.pdf',
  lab4: 'lab4-slides.pdf',
  lab5: 'lab5-slides.pdf',
  general: 'lab1-slides.pdf',
};

export function parsePptRefChips(refText: string, chapterId: string): ParsedPptChip[] {
  const chips: ParsedPptChip[] = [];
  const seen = new Set<string>();

  const re =
    /(lab[1-5]-slides\.pdf|lab[1-4]-manual-scans\.pdf)(?:\s*S(\d+)(?:[–-](?:S)?(\d+))?)?/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(refText)) !== null) {
    const docFile = m[1];
    const shortName = DECK_LABELS[docFile] ?? docFile;
    const slideNum = m[2] ? parseInt(m[2], 10) : 1;
    const rangeEnd = m[3] ? `~${parseInt(m[3], 10)}` : '';
    const key = `${docFile}:${slideNum}`;
    if (seen.has(key)) continue;
    seen.add(key);
    chips.push({
      docFile,
      slideNum,
      label: m[2] ? `${shortName} 第${slideNum}${rangeEnd}页` : `${shortName} 首页`,
    });
  }

  if (chips.length === 0) {
    const fallbackDeck = CHAPTER_TO_DECK[chapterId] ?? 'lab1-slides.pdf';
    const shortName = DECK_LABELS[fallbackDeck] ?? fallbackDeck;
    chips.push({
      docFile: fallbackDeck,
      slideNum: 1,
      label: `${shortName} 第1页`,
    });
  }

  return chips.slice(0, 3);
}
