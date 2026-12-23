import { useEffect, useMemo, useRef, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  ClipboardCheck,
  Flame,
  Keyboard,
  Layers,
  Search,
  X,
} from 'lucide-react';
import type { MockPaper } from '../types';
import type { CramCategoryId } from '../data/examCramData';
import type { StudyCardSummary, StudyProblemSummary } from '../data/studyIndex.generated';
import { expandSearchQuery, scoreSmartText } from '../utils/smartSearch';
import { stripMarkdownPlain } from '../utils/markdownPlain';

const STATIC_PAPER_SHORTCUTS: Array<{ id: number; title: string }> = [
  { id: 1, title: '★ 老师课堂提问、课件思考题与拓展设计全集（实验 1–5 必做）' },
  { id: 2, title: '实验1 · 共射单管放大电路（报告撰写全拆解）' },
  { id: 3, title: '实验2 · 两级阻容耦合放大电路（报告撰写全拆解）' },
  { id: 4, title: '实验3 · 差动直流放大电路（报告撰写全拆解）' },
  { id: 5, title: '实验4 · 负反馈放大电路（报告撰写全拆解）' },
  { id: 6, title: '实验5 · 集成运放波形变换电路（报告撰写全拆解）' },
  { id: 7, title: '仪器操作规范、Multisim 仿真与误差分析专题卷' },
];

const STATIC_CRAM_SHORTCUTS: Array<{
  cat: 'all' | CramCategoryId;
  title: string;
  meta: string;
  keywords: string;
}> = [
  {
    cat: 'all',
    title: '考前速背 · 实验核心必背总库',
    meta: '考前速背 · 盲背自测 + 口诀 + A4 打印',
    keywords: '速背 必背 口诀 汇总 冲刺 盲背 cram 模电',
  },
  {
    cat: 'instructor',
    title: '实验 1–5 老师课堂要求与评分要点（12 条）',
    meta: '考前速背 · 老师课堂要求',
    keywords: '老师 课堂 原话 四板斧 1.5V 1.5倍 银色导线 一拖二 1993 电流串联 5.1V',
  },
  {
    cat: 'units',
    title: '1 kHz 容抗、CMRR 分贝与 Vpp/Vpk 换算总表',
    meta: '考前速背 · 容抗与单位换算',
    keywords: '容抗 换算 1kHz dB CMRR Vpp Vpk 时间常数 量化',
  },
  {
    cat: 'corollaries',
    title: '高频实验二级结论速查（8 条）',
    meta: '考前速背 · 高频实验结论',
    keywords: '二级结论 减半 收敛 级间隔离 2倍 1%失配 3ui 未缓冲',
  },
  {
    cat: 'conclusions',
    title: '跨实验核心对照表（4 张）',
    meta: '考前速背 · 跨实验对照表',
    keywords: '总表 AC DC 耦合 负反馈组态 方案对比 二极管挡',
  },
  {
    cat: 'templates',
    title: '模电实验报告标准写作骨架与拓展题模板',
    meta: '考前速背 · 报告写作骨架',
    keywords: '报告 模板 骨架 拓展题 五节 误差归因',
  },
  {
    cat: 'playbooks',
    title: '实验室现场排错与逐级调零套路',
    meta: '考前速背 · 现场排错套路',
    keywords: '排错 OUT2 调零 银色导线 RP1 RP2',
  },
];

type PaletteItem =
  | { kind: 'reader'; id: string; title: string; meta: string }
  | { kind: 'cram'; id: 'all' | CramCategoryId; title: string; meta: string }
  | { kind: 'card'; id: string; title: string; meta: string }
  | { kind: 'problem'; id: string; title: string; meta: string }
  | { kind: 'paper'; id: number; title: string; meta: string };

export function CommandPaletteModal({
  open,
  cards,
  problems,
  papers,
  onClose,
  onSelectCard,
  onSelectProblem,
  onSelectPaper,
  onSelectCram,
  onSearchReader,
}: {
  open: boolean;
  cards: StudyCardSummary[];
  problems: StudyProblemSummary[];
  papers?: MockPaper[];
  onClose: () => void;
  onSelectCard: (cardId: string) => void;
  onSelectProblem: (problemId: string) => void;
  onSelectPaper: (paperId: number) => void;
  onSelectCram?: (cat: 'all' | CramCategoryId) => void;
  onSearchReader: (query: string) => void;
}) {
  const [query, setQuery] = useState('');
  const [exactOnly, setExactOnly] = useState(false);
  const [activeIdx, setActiveIdx] = useState(0);
  const inputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    if (!open) return;
    setActiveIdx(0);
    const prev = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    window.setTimeout(() => {
      inputRef.current?.focus();
      inputRef.current?.select();
    }, 20);
    return () => {
      document.body.style.overflow = prev;
    };
  }, [open]);

  const expanded = useMemo(() => expandSearchQuery(query, { exactOnly }), [query, exactOnly]);

  const items = useMemo<PaletteItem[]>(() => {
    const out: PaletteItem[] = [];
    const q = query.trim();
    if (q) {
      out.push({
        kind: 'reader',
        id: q,
        title: `在全文检索中搜索「${q}」`,
        meta:
          expanded.expandedAliases.length > 0
            ? `已自动扩展：${expanded.expandedAliases.slice(0, 4).join(' / ')}`
            : '跨 8,122 段教材与报告文本、406 条课件录音稿与 86 页 PDF 报告与笔记',
      });
    }

    const paperList = papers && papers.length > 0 ? papers : STATIC_PAPER_SHORTCUTS;

    if (onSelectCram) {
      STATIC_CRAM_SHORTCUTS.map((scItem) => ({
        scItem,
        sc: q ? scoreSmartText(`${scItem.title} ${scItem.meta} ${scItem.keywords}`, expanded) : 1,
      }))
        .filter((x) => x.sc > 0)
        .sort((a, b) => b.sc - a.sc)
        .slice(0, q ? 3 : 1)
        .forEach(({ scItem }) => {
          out.push({
            kind: 'cram',
            id: scItem.cat,
            title: scItem.title,
            meta: scItem.meta,
          });
        });
    }

    cards
      .map((c) => ({ c, sc: scoreSmartText(c.searchText, expanded) }))
      .filter((x) => x.sc > 0)
      .sort((a, b) => b.sc - a.sc)
      .slice(0, q ? 5 : 4)
      .forEach(({ c }) => {
        out.push({
          kind: 'card',
          id: c.id,
          title: stripMarkdownPlain(c.title),
          meta: `考点精读 · ${c.syllabusTag}`,
        });
      });

    problems
      .map((p) => ({ p, sc: scoreSmartText(p.searchText, expanded) }))
      .filter((x) => x.sc > 0)
      .sort((a, b) => b.sc - a.sc)
      .slice(0, q ? 5 : 4)
      .forEach(({ p }) => {
        out.push({
          kind: 'problem',
          id: p.id,
          title: stripMarkdownPlain(p.title),
          meta: `真题精讲 · ${p.sourceBadge} · ${p.typeLabel}`,
        });
      });

    paperList
      .map((p) => ({ p, sc: scoreSmartText(`${p.id} ${p.title}`, expanded) }))
      .filter((x) => x.sc > 0)
      .sort((a, b) => b.sc - a.sc)
      .slice(0, q ? 4 : 3)
      .forEach(({ p }) => {
        out.push({ kind: 'paper', id: p.id, title: p.title, meta: `在线刷题 · 套卷 ${p.id}` });
      });

    return out;
  }, [query, expanded, cards, problems, papers]);

  useEffect(() => {
    setActiveIdx(0);
  }, [query, exactOnly]);

  const runItem = (item: PaletteItem) => {
    if (item.kind === 'reader') onSearchReader(item.id);
    else if (item.kind === 'cram') onSelectCram?.(item.id);
    else if (item.kind === 'card') onSelectCard(item.id);
    else if (item.kind === 'problem') onSelectProblem(item.id);
    else onSelectPaper(item.id);
    onClose();
  };

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        e.preventDefault();
        onClose();
      } else if (e.key === 'ArrowDown') {
        e.preventDefault();
        setActiveIdx((i) => Math.min(items.length - 1, i + 1));
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        setActiveIdx((i) => Math.max(0, i - 1));
      } else if (e.key === 'Enter' && items[activeIdx]) {
        e.preventDefault();
        runItem(items[activeIdx]);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, items, activeIdx, onClose]);

  if (!open) return null;

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-label="全局快速检索与跳转"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="palette-modal">
        <div className="palette-modal__head">
          <Search size={17} className="search-field__icon" aria-hidden="true" />
          <input
            ref={inputRef}
            type="search"
            className="palette-modal__input"
            placeholder="搜考点、真题、套卷或缩写（如 快排、BST、MST、hfm、dijksta）…"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          {query && (
            <button
              type="button"
              className="icon-btn icon-btn--xs"
              aria-label="清空搜索"
              onClick={() => setQuery('')}
            >
              <X size={14} aria-hidden="true" />
            </button>
          )}
          <button type="button" className="btn btn--ghost btn--xs" onClick={onClose}>
            ESC
          </button>
        </div>

        {expanded.availableAliases.length > 0 && (
          <div className="palette-modal__alias">
            <span>
              {exactOnly
                ? '已开启「仅搜原词」（未展开同义词）'
                : `智能扩展同义词：${expanded.expandedAliases.slice(0, 5).join(' · ')}`}
            </span>
            <button
              type="button"
              className="btn btn--ghost btn--xs"
              onClick={() => setExactOnly((v) => !v)}
            >
              {exactOnly ? '恢复同义词扩展' : '仅搜原词'}
            </button>
          </div>
        )}

        <div className="palette-modal__list" role="listbox" aria-label="快捷跳转结果">
          {items.length === 0 ? (
            <div className="combobox__empty">未找到匹配项，按 Enter 可尝试在全文检索中查找</div>
          ) : (
            items.map((item, idx) => {
              const active = idx === activeIdx;
              return (
                <button
                  key={`${item.kind}-${item.id}`}
                  type="button"
                  role="option"
                  aria-selected={active}
                  className={active ? 'palette-item palette-item--active' : 'palette-item'}
                  onMouseEnter={() => setActiveIdx(idx)}
                  onClick={() => runItem(item)}
                >
                  <span className="palette-item__icon" aria-hidden="true">
                    {item.kind === 'reader' ? (
                      <Search size={15} />
                    ) : item.kind === 'cram' ? (
                      <Flame size={15} />
                    ) : item.kind === 'card' ? (
                      <BookOpen size={15} />
                    ) : item.kind === 'problem' ? (
                      <ClipboardCheck size={15} />
                    ) : (
                      <Layers size={15} />
                    )}
                  </span>
                  <span className="palette-item__body">
                    <span className="palette-item__title">{item.title}</span>
                    <span className="palette-item__meta">{stripMarkdownPlain(item.meta)}</span>
                  </span>
                  <ArrowRight size={14} className="palette-item__go" aria-hidden="true" />
                </button>
              );
            })
          )}
        </div>

        <footer className="palette-modal__foot">
          <span>↑ ↓ 选择 · Enter 跳转 · 支持简称（快排 / BST / MST）与拼音首字母（hfm / gjlj）</span>
        </footer>
      </div>
    </div>
  );
}

export function ShortcutsHelpModal({
  open,
  onClose,
}: {
  open: boolean;
  onClose: () => void;
}) {
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, onClose]);

  if (!open) return null;

  const rows: Array<[string, string]> = [
    ['Ctrl / ⌘ + K', '打开全局快搜与直达面板（支持同义词与拼音首字母）'],
    ['?', '打开 / 关闭本快捷键速查弹窗'],
    ['A – D 或 1 – 4', '在线刷题视图中快速选择当前题选项'],
    ['← / →', '在线刷题切换上一题 / 下一题；文档预览弹窗内上下翻页'],
    ['Esc', '关闭当前弹窗、抽屉或退出全屏思维导图'],
    ['滚轮 / 双击 / 拖拽', '思维导图 60%–800% 原生矢量缩放、定点放大与平移'],
  ];

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-label="键盘快捷键速查"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="shortcuts-modal">
        <header className="shortcuts-modal__head">
          <div className="btn-group">
            <Keyboard size={17} aria-hidden="true" />
            <strong>键盘快捷键速查</strong>
          </div>
          <button
            type="button"
            className="icon-btn icon-btn--sm"
            aria-label="关闭快捷键弹窗"
            onClick={onClose}
          >
            <X size={16} aria-hidden="true" />
          </button>
        </header>
        <div className="shortcuts-modal__body">
          {rows.map(([keys, desc]) => (
            <div key={keys} className="shortcut-row">
              <kbd className="kbd-hint shortcut-row__key">{keys}</kbd>
              <span className="shortcut-row__desc">{desc}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
