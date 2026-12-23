import { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  ArrowRight,
  ArrowUpRight,
  BookOpen,
  ChevronDown,
  ClipboardCheck,
  Clock,
  FileArchive,
  FileText,
  Flame,
  Layers,
  Network,
  Play,
  Presentation,
  Printer,
  Search,
  Sigma,
  Target,
  Trash2,
  Zap,
} from 'lucide-react';
import type {
  Chapter,
  ContextDrawerTarget,
  MaterialsManifest,
  MockPracticeState,
  UserAnnotationState,
} from '../types';
import type { StudyCardSummary, StudyProblemSummary } from '../data/studyIndex.generated';
import { MIND_MAP_HOTSPOTS } from '../data/mindMapLinks.generated';
import type { CramCategoryId } from '../data/examCramData';
import type { MindMapHotspot } from '../data/mindMapLinks.generated';
import {
  RENDERED_CHAPTER_BLUEPRINTS,
  RENDERED_SORT_COMPARE_ROWS,
  RENDERED_STRUCTURE_COMPARE_ROWS,
} from '../data/blueprintHtml.generated';
import { formatRelativeTime } from '../utils/resumeStore';
import type { ResumeState } from '../utils/resumeStore';
import { stripMarkdownPlain } from '../utils/markdownPlain';
import { InteractiveMindMapStage } from './InteractiveMindMapStage';
import { ScrollStrip, UsageTipPopover } from './UiPrimitives';

type PdfOpenTarget = Extract<ContextDrawerTarget, { kind: 'pdf' }>;

interface MindMapItem {
  id: string;
  label: string;
  file: string;
  chapterId: string;
  caption: string;
}

const MIND_MAPS: MindMapItem[] = [
  {
    id: 'overview',
    label: '全课总纲',
    file: 'overview-mindmap.svg',
    chapterId: 'all',
    caption: '《模拟电子技术实验》实验 1–5 知识架构、仪器规范与报告拆解全景矢量导图',
  },
  {
    id: 'lab1',
    label: '实验1 单管共射',
    file: 'lab1-mindmap.svg',
    chapterId: 'lab1',
    caption: '实验 1：分压偏置静态工作点、CE 接断 2×2 动态指标、Ri/Ro 测量、四板斧排错与失真仿真',
  },
  {
    id: 'lab2',
    label: '实验2 两级阻容',
    file: 'lab2-mindmap.svg',
    chapterId: 'lab2',
    caption: '实验 2：双级 2N2222A 静态分工、级间加载、示波器 AC 耦合与板端 1.5 倍增益拓展设计',
  },
  {
    id: 'lab3',
    label: '实验3 差动直流',
    file: 'lab3-mindmap.svg',
    chapterId: 'lab3',
    caption: '实验 3：±12V 串联电源、调零、Re1 与 V3 恒流源共模抑制对比、一拖二纯共模与 1 kHz 交流测量',
  },
  {
    id: 'lab4',
    label: '实验4 负反馈',
    file: 'lab4-mindmap.svg',
    chapterId: 'lab4',
    caption: '实验 4：电压串联开闭环对比、反馈网络负载效应修正、电流串联 2 倍拓展与浮地差测',
  },
  {
    id: 'lab5',
    label: '实验5 运放波形',
    file: 'lab5-mindmap.svg',
    chapterId: 'lab5',
    caption: '实验 5：四片 UA741CD 模块化级联、双向 1N4733A 限幅、同相搬移、实用积分、带载规律与思考题',
  },
];

interface KnowledgeFrameworkProps {
  chapters: Chapter[];
  cardIndex: StudyCardSummary[];
  problemIndex: StudyProblemSummary[];
  userState: UserAnnotationState;
  mockPractice: MockPracticeState;
  resumeState: ResumeState;
  dueSrsCount: number;
  manifest: MaterialsManifest | null;
  initialMindMapId?: string;
  mindMapReturnNonce?: number;
  onClearResume: () => void;
  onExportNotesMd: () => void;
  onSwitchView: (
    view: 'framework' | 'knowledge' | 'formulas' | 'cram' | 'problems' | 'mockbank' | 'reader',
  ) => void;
  onOpenFormulasView: (sub: 'topics' | 'formulas', topicId?: string) => void;
  onOpenCramView: (cat?: 'all' | CramCategoryId) => void;
  cramMemorizedCount: number;
  cramTotalCount: number;
  onLaunchTreeGraph65: () => void;
  onJumpToCard: (cardId: string) => void;
  onJumpToProblem: (problemId: string) => void;
  onJumpToChapterCards: (chapterId: string) => void;
  onJumpToChapterProblems: (chapterId: string) => void;
  onJumpToChapterQuiz: (chapterId: string) => void;
  onJumpToPaper: (paperId: number, questionIdx?: number) => void;
  onJumpToSrsReview: () => void;
  onJumpToReaderDoc: (docFile: string, isPpt: boolean) => void;
  onJumpToMaterials: () => void;
  onJumpToTeacherPicked: () => void;
  onSelectMindMapNode: (hotspot: MindMapHotspot) => void;
  onOpenPptRef: (docFile: string, slideNum: number) => void;
  onOpenPdf: (target: PdfOpenTarget) => void;
}

export function KnowledgeFramework({
  chapters,
  cardIndex,
  problemIndex,
  userState,
  mockPractice,
  resumeState,
  dueSrsCount,
  manifest,
  initialMindMapId,
  mindMapReturnNonce,
  onClearResume,
  onExportNotesMd,
  onSwitchView,
  onOpenFormulasView,
  onOpenCramView,
  cramMemorizedCount,
  cramTotalCount,
  onLaunchTreeGraph65,
  onJumpToCard,
  onJumpToProblem,
  onJumpToChapterCards,
  onJumpToChapterProblems,
  onJumpToChapterQuiz,
  onJumpToPaper,
  onJumpToSrsReview,
  onJumpToReaderDoc,
  onJumpToMaterials,
  onJumpToTeacherPicked,
  onSelectMindMapNode,
  onOpenPptRef,
  onOpenPdf,
}: KnowledgeFrameworkProps) {
  const [activeMapId, setActiveMapId] = useState<string>(() => {
    if (!initialMindMapId) return 'overview';
    return MIND_MAPS.some((m) => m.id === initialMindMapId) ? initialMindMapId : 'overview';
  });
  const [showCollectionDetails, setShowCollectionDetails] = useState(false);
  const baseUrl = import.meta.env.BASE_URL;

  useEffect(() => {
    if (!mindMapReturnNonce) return;
    if (initialMindMapId && MIND_MAPS.some((m) => m.id === initialMindMapId)) {
      setActiveMapId(initialMindMapId);
    }
    window.setTimeout(() => {
      document.getElementById('mindmap-section')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 60);
  }, [initialMindMapId, mindMapReturnNonce]);

  const activeMap = MIND_MAPS.find((m) => m.id === activeMapId) ?? MIND_MAPS[0];
  const activeHotspots = useMemo(() => {
    const key = activeMap.file.replace('-mindmap.svg', '');
    return MIND_MAP_HOTSPOTS[key] ?? [];
  }, [activeMap.file]);
  const totalBookHighlights = useMemo(
    () => cardIndex.reduce((acc, c) => acc + c.anchorCount, 0),
    [cardIndex],
  );

  const chapterStats = useMemo(() => {
    const map: Record<string, { cards: number; problems: number }> = {};
    chapters.forEach((ch) => {
      map[ch.id] = {
        cards: cardIndex.filter((c) => c.chapterId === ch.id).length,
        problems: problemIndex.filter((p) => p.chapterId === ch.id).length,
      };
    });
    return map;
  }, [chapters, cardIndex, problemIndex]);

  const chapterMasteryRows = useMemo(() => {
    const subs = mockPractice.paperSubmissions;
    const latestQuizAcc = subs.length > 0 ? subs[0].accuracyPct : null;
    const rows = chapters.map((ch) => {
      const chCards = cardIndex.filter((c) => c.chapterId === ch.id);
      let anchorsTotal = 0;
      let anchorsDone = 0;
      for (const c of chCards) {
        anchorsTotal += c.anchorCount;
        for (let idx = 0; idx < c.anchorCount; idx += 1) {
          if (userState.checkedIds[`${c.id}-a-${idx}`]) anchorsDone += 1;
        }
      }
      const cardPct = anchorsTotal > 0 ? Math.round((anchorsDone / anchorsTotal) * 100) : 0;

      const chProbs = problemIndex.filter((p) => p.chapterId === ch.id);
      const probsDone = chProbs.filter((p) => Boolean(userState.solvedProblems[p.id])).length;
      const probPct = chProbs.length > 0 ? Math.round((probsDone / chProbs.length) * 100) : null;

      const chTitleShort = ch.title.slice(0, 2);
      const chSubs = subs.filter(
        (s) =>
          s.paperTitle?.includes(`实验${ch.num}`) ||
          s.paperTitle?.includes(chTitleShort) ||
          s.paperTitle?.toLowerCase().includes(ch.id),
      );
      const quizPct =
        chSubs.length > 0
          ? Math.round(chSubs.reduce((sum, s) => sum + s.accuracyPct, 0) / chSubs.length)
          : null;

      const parts = [cardPct];
      if (probPct !== null) parts.push(probPct);
      if (quizPct !== null) parts.push(quizPct);
      const overallPct = Math.round(parts.reduce((a, b) => a + b, 0) / parts.length);
      const started = anchorsDone > 0 || probsDone > 0 || quizPct !== null;

      let weakestKind: 'cards' | 'problems' | 'quiz' = 'cards';
      let weakestLabel = '补强考点卡';
      if (probPct !== null && probPct <= cardPct) {
        weakestKind = 'problems';
        weakestLabel = '练本章真题';
      } else if (quizPct !== null && quizPct < 80) {
        weakestKind = 'quiz';
        weakestLabel = '刷本章客观题';
      } else if (cardPct === 100 && (probPct === null || probPct === 100)) {
        weakestKind = 'quiz';
        weakestLabel = '冲刺章节刷题';
      }

      return {
        ch,
        anchorsDone,
        anchorsTotal,
        cardPct,
        probsDone,
        probsTotal: chProbs.length,
        probPct,
        quizPct: quizPct ?? latestQuizAcc,
        hasDirectQuiz: quizPct !== null,
        started,
        overallPct,
        weakestKind,
        weakestLabel,
      };
    });

    const anyStarted = rows.some((r) => r.started);
    if (anyStarted) {
      return [...rows].sort((a, b) => a.overallPct - b.overallPct || a.ch.num - b.ch.num);
    }
    return rows;
  }, [chapters, cardIndex, problemIndex, userState, mockPractice.paperSubmissions]);

  const hasAnyMasteryData = useMemo(
    () => chapterMasteryRows.some((r) => r.started),
    [chapterMasteryRows],
  );

  const hasResume = Boolean(
    resumeState.knowledgeCardId || resumeState.problemId || resumeState.paperId || dueSrsCount > 0,
  );
  const resumeRelTime = formatRelativeTime(resumeState.updatedAt);

  return (
    <div className="framework-page">
      {/* Print-only A4 Header */}
      <header className="print-only-header">
        <h1>广工《模拟电子技术实验》速查纸（A4 双栏打印版）</h1>
        <p>覆盖实验 1–5 实测与仿真核心参数、负反馈组态与运放级联公式速查 · 模电实验工作台</p>
      </header>

      {/* Hero Panel */}
      <section className="hero-panel no-print" aria-label="模拟电子技术实验总览">
        <div className="hero-panel__top hero-panel__note">
          <span className="hero-panel__tape" aria-hidden="true" />
          <div className="hero-panel__copy">
            <div className="hero-panel__eyebrow">
              <span className="badge badge--accent">广工《模拟电子技术实验》报告拆题与资料工作台</span>
              <div className="btn-group">
                <button
                  type="button"
                  className="btn btn--secondary btn--sm"
                  onClick={() => window.print()}
                  title="将实验 1–5 核心公式、排错提醒与两张速查表排成 A4 双栏打印版"
                >
                  <Printer size={14} aria-hidden="true" />
                  <span>打印 A4 速查纸</span>
                </button>
                <button
                  type="button"
                  className="btn btn--secondary btn--sm"
                  onClick={onExportNotesMd}
                  title="汇总导出所有实验个人笔记、已掌握打卡与错题本（Markdown）"
                >
                  <FileText size={14} aria-hidden="true" />
                  <span>导出我的笔记</span>
                </button>
                <UsageTipPopover
                  label="使用说明"
                  summary="页面集成 6 张可点框格的无损矢量思维导图、实验 1–5 核心蓝图与实测/仿真参数速查表；全部 235 份本地原件已完整归档至「资料档案」板块，刷题区每道题均支持一键无解析截图复制到剪贴板。"
                />
              </div>
            </div>
            <h1 className="hero-panel__title">
              实验架构与拆题<span className="hero-panel__hl">总览</span>
            </h1>
            <p className="hero-panel__lead">
              完整上传实验 1–5 本地全部资料（235 份原件，含 5 份正式报告、51 个 Multisim 电路、课件、录音文字稿、示波器波形与 371 页教材扫描卷），把全部报告内容与老师课堂提问逐题拆解为 143 道在线互动题目。
            </p>
            <button
              type="button"
              className="btn btn--ghost btn--xs hero-expander-btn"
              aria-expanded={showCollectionDetails}
              onClick={() => setShowCollectionDetails((v) => !v)}
            >
              <span>{showCollectionDetails ? '收起收录详情' : '查看收录详情'}</span>
              <ChevronDown
                size={14}
                aria-hidden="true"
                style={{
                  transform: showCollectionDetails ? 'rotate(180deg)' : 'none',
                  transition: 'transform 160ms var(--ease-out)',
                }}
              />
            </button>
            {showCollectionDetails && (
              <p className="hero-panel__details">
                完整收录实验 1（共射单管放大）、实验 2（两级阻容耦合放大）、实验 3（差动直流放大）、实验 4（负反馈放大电路）与实验 5（集成运放波形变换电路）本地全部资料：5 份最终编译 PDF 与 LaTeX 源码、5 套课堂课件 PDF 及原图包、全部课堂录音文字稿与原始实测日志、51 个 Multisim 14.3 电路文件与网表数据包、全套仿真原理图与示波器图集、实验台实拍图集、实验指导书、转写教材 Word 4 卷及 371 张原始教材 HEIC 合成的 4 册高清 PDF，共 235 份可查可下原件；配套 6 张交互矢量思维导图、12 张精读卡、16 道报告深度精讲、24 条公式、6 大专题、60 条考前速背与 7 套 143 题在线拆题刷题库。
              </p>
            )}
          </div>
        </div>

        <div className="kpi-grid" aria-label="资料统计">
          <div className="kpi-tile">
            <span className="kpi-tile__icon kpi-tile__icon--accent" aria-hidden="true">
              <Network size={18} />
            </span>
            <div className="kpi-tile__body">
              <span className="kpi-tile__val num">6</span>
              <span className="kpi-tile__label">矢量思维导图（101 框可点）</span>
            </div>
          </div>
          <div className="kpi-tile">
            <span className="kpi-tile__icon kpi-tile__icon--success" aria-hidden="true">
              <Layers size={18} />
            </span>
            <div className="kpi-tile__body">
              <span className="kpi-tile__val num">143</span>
              <span className="kpi-tile__label">报告拆题与老师提问（102 客观）</span>
            </div>
          </div>
          <div className="kpi-tile">
            <span className="kpi-tile__icon kpi-tile__icon--info" aria-hidden="true">
              <Presentation size={18} />
            </span>
            <div className="kpi-tile__body">
              <span className="kpi-tile__val num">492</span>
              <span className="kpi-tile__label">页课件、录音稿与报告 PDF</span>
            </div>
          </div>
          <button
            type="button"
            className="kpi-tile kpi-tile--interactive"
            onClick={onJumpToMaterials}
            title="前往「资料档案」板块浏览并下载全部 235 份本地原件"
          >
            <span className="kpi-tile__icon kpi-tile__icon--warn" aria-hidden="true">
              <FileArchive size={18} />
            </span>
            <div className="kpi-tile__body">
              <span className="kpi-tile__val num">{manifest?.totalFiles ?? 235}</span>
              <span className="kpi-tile__label">份可查可下原件 ↗</span>
            </div>
          </button>
        </div>
      </section>

      {/* Continue Learning (继续学习) Strip */}
      {hasResume && (
        <section className="resume-strip no-print" aria-label="继续上次学习">
          <div className="resume-strip__head">
            <Clock size={15} aria-hidden="true" />
            <strong>继续学习</strong>
            {resumeRelTime && <span className="resume-strip__time">{resumeRelTime}</span>}
          </div>
          <div className="resume-strip__actions">
            {dueSrsCount > 0 && (
              <button type="button" className="btn btn--primary btn--sm" onClick={onJumpToSrsReview}>
                <Play size={13} aria-hidden="true" />
                <span>今日错题待复习（{dueSrsCount} 题）</span>
              </button>
            )}
            {resumeState.paperId && (
              <button
                type="button"
                className="btn btn--secondary btn--sm"
                onClick={() => onJumpToPaper(resumeState.paperId!, resumeState.questionIdx)}
              >
                <Layers size={13} aria-hidden="true" />
                <span>
                  续刷：{resumeState.paperTitle?.slice(0, 14) ?? `套卷 ${resumeState.paperId}`} 第{' '}
                  {(resumeState.questionIdx ?? 0) + 1} 题
                  {resumeState.paperUpdatedAt
                    ? ` · ${formatRelativeTime(resumeState.paperUpdatedAt)}`
                    : ''}
                </span>
              </button>
            )}
            {resumeState.problemId && (
              <button
                type="button"
                className="btn btn--secondary btn--sm"
                onClick={() => onJumpToProblem(resumeState.problemId!)}
              >
                <ClipboardCheck size={13} aria-hidden="true" />
                <span>
                  续看真题：{stripMarkdownPlain(resumeState.problemTitle ?? '').slice(0, 14)}
                  {resumeState.problemUpdatedAt
                    ? ` · ${formatRelativeTime(resumeState.problemUpdatedAt)}`
                    : ''}
                </span>
              </button>
            )}
            {resumeState.knowledgeCardId && (
              <button
                type="button"
                className="btn btn--secondary btn--sm"
                onClick={() => onJumpToCard(resumeState.knowledgeCardId!)}
              >
                <BookOpen size={13} aria-hidden="true" />
                <span>
                  续读考点：{stripMarkdownPlain(resumeState.knowledgeCardTitle ?? '').slice(0, 14)}
                  {resumeState.knowledgeCardUpdatedAt
                    ? ` · ${formatRelativeTime(resumeState.knowledgeCardUpdatedAt)}`
                    : ''}
                </span>
              </button>
            )}
            {(resumeState.paperId || resumeState.problemId || resumeState.knowledgeCardId) && (
              <button
                type="button"
                className="btn btn--ghost btn--xs"
                onClick={onClearResume}
                title="清除最近学习记录"
              >
                <Trash2 size={13} aria-hidden="true" />
                <span>清除</span>
              </button>
            )}
          </div>
        </section>
      )}

      {/* 4 Balanced Module Entry Cards */}
      <section className="module-grid no-print" aria-label="四大工作区模块入口">
        <a
          href="?view=knowledge"
          className="module-card"
          onClick={(e) => {
            e.preventDefault();
            onSwitchView('knowledge');
          }}
        >
          <div className="module-card__top">
            <span className="module-card__icon">
              <BookOpen size={18} aria-hidden="true" />
            </span>
            <span className="badge num">12 卡 · {totalBookHighlights} 处定位</span>
          </div>
          <h3 className="module-card__title">实验精读 · 教材对照</h3>
          <p className="module-card__desc">实验 1–5 报告要点、转写教材原文金橙高亮与仪器排错批注</p>
          <span className="module-card__go">
            开始精读 <ArrowRight size={14} aria-hidden="true" />
          </span>
        </a>

        <a
          href="?view=problems"
          className="module-card"
          onClick={(e) => {
            e.preventDefault();
            onSwitchView('problems');
          }}
        >
          <div className="module-card__top">
            <span className="module-card__icon">
              <ClipboardCheck size={18} aria-hidden="true" />
            </span>
            <span className="badge num">16 道精讲</span>
          </div>
          <h3 className="module-card__title">报告精讲</h3>
          <p className="module-card__desc">原理推导、实测误差分析、板端 1.5 倍与 CSFB 拓展设计全解</p>
          <span className="module-card__go">
            查看报告精讲 <ArrowRight size={14} aria-hidden="true" />
          </span>
        </a>

        <a
          href="?view=mockbank"
          className="module-card"
          onClick={(e) => {
            e.preventDefault();
            onSwitchView('mockbank');
          }}
        >
          <div className="module-card__top">
            <span className="module-card__icon">
              <Layers size={18} aria-hidden="true" />
            </span>
            <span className="badge num">7 卷 · 143 题</span>
          </div>
          <h3 className="module-card__title">报告拆题刷题</h3>
          <p className="module-card__desc">报告内容逐题拆解、含老师全部提问与无解析一键截图复制</p>
          <span className="module-card__go">
            开始刷题 <ArrowRight size={14} aria-hidden="true" />
          </span>
        </a>

        <a
          href="?view=reader"
          className="module-card"
          onClick={(e) => {
            e.preventDefault();
            onSwitchView('reader');
          }}
        >
          <div className="module-card__top">
            <span className="module-card__icon">
              <Search size={18} aria-hidden="true" />
            </span>
            <span className="badge num">8,614 单元 · {manifest?.totalFiles ?? 235} 份资料</span>
          </div>
          <h3 className="module-card__title">资料档案中心</h3>
          <p className="module-card__desc">全文检索教材、课件与报告，在线预览并下载全部 235 份本地原件</p>
          <span className="module-card__go">
            打开资料档案 <ArrowRight size={14} aria-hidden="true" />
          </span>
        </a>
      </section>

      {/* High-ROI Pre-Exam Cram Vault Banner */}
      <section className="cram-home-banner no-print" aria-label="考前速背总库入口">
        <div className="cram-home-banner__copy">
          <div className="badge-row">
            <span className="eyebrow">实验考前突击 · 高频结论集中背诵</span>
            <span className="badge badge--accent num">
              已背会 {cramMemorizedCount} / {cramTotalCount} 条
            </span>
          </div>
          <h2 className="cram-home-banner__title">
            实验速背总库：老师课堂要求 · 核心公式 · 单位与电抗换算 · 二级结论 · 报告模板 · 排错手册
          </h2>
          <p className="cram-home-banner__desc">
            集中整理实验 1–5 老师课堂明确要求与报告撰写高频结论（共 {cramTotalCount} 条），支持盲背遮挡自测、标星打卡、A4 打印与 Markdown 导出。
          </p>
        </div>
        <div className="cram-home-banner__actions">
          <button
            type="button"
            className="btn btn--primary btn--sm"
            onClick={() => onOpenCramView('all')}
          >
            <Flame size={14} aria-hidden="true" />
            <span>进入速背总库</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenCramView('instructor')}
          >
            <span>老师课堂要求（12）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenCramView('units')}
          >
            <span>单位与分贝换算</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenCramView('corollaries')}
          >
            <span>8 条实验二级结论</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenCramView('templates')}
          >
            <span>3 套报告撰写模板</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenCramView('playbooks')}
          >
            <span>3 套现场排错流程</span>
          </button>
        </div>
      </section>

      {/* Featured Formulas & 6 Special Topics Banner */}
      <section className="ft-home-banner no-print" aria-label="核心公式与实验专题入口">
        <div className="ft-home-banner__copy">
          <span className="eyebrow">专题精练 · 覆盖实验 1–5 核心定量推导</span>
          <h2 className="ft-home-banner__title">
            全课 24 条核心公式总览 · 6 大实验深度专题 · 关键参数挖空自测
          </h2>
          <p className="ft-home-banner__desc">
            独立梳理静态工作点、动态指标、负反馈修正与运放波形变换公式，设 6 大深度专题（CE 接断证明、1.5 倍板端改进、恒流源 CMRR、电压串联负载效应、电流串联浮地拓展、四运放级联设计）。
          </p>
        </div>
        <div className="ft-home-banner__actions">
          <button
            type="button"
            className="btn btn--primary btn--sm"
            onClick={() => onOpenFormulasView('topics')}
          >
            <Sigma size={14} aria-hidden="true" />
            <span>进入 6 大专题</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenFormulasView('formulas')}
          >
            <span>查看 24 条公式总览</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={onLaunchTreeGraph65}
          >
            <Target size={14} aria-hidden="true" />
            <span>核心重难点综合专练</span>
          </button>
        </div>
      </section>

      {/* Quick Start Shortcuts + Resource Links */}
      <section className="quick-start-panel no-print" aria-label="快速开始">
        <div className="quick-start-panel__head">
          <h2 className="section-label">快速开始</h2>
          <span className="section-hint">一键直达老师全部提问与各实验报告拆题卷</span>
        </div>

        <div className="shortcut-grid">
          <button type="button" className="shortcut-card" onClick={() => onJumpToPaper(1)}>
            <div className="shortcut-card__top">
              <span className="badge badge--accent">必做合集</span>
              <ArrowUpRight size={15} className="shortcut-card__arrow" aria-hidden="true" />
            </div>
            <strong className="shortcut-card__title">★ 老师课堂提问与思考题全集</strong>
            <span className="shortcut-card__meta num">40 题 · 课堂录音原问 + 课件思考题 + 拓展设计</span>
          </button>

          <button type="button" className="shortcut-card" onClick={() => onJumpToPaper(2)}>
            <div className="shortcut-card__top">
              <span className="badge badge--accent">实验 1</span>
              <ArrowUpRight size={15} className="shortcut-card__arrow" aria-hidden="true" />
            </div>
            <strong className="shortcut-card__title">共射单管放大电路报告拆题</strong>
            <span className="shortcut-card__meta num">28 题 · Q 点 / CE 接断 / Ri Ro / 失真仿真</span>
          </button>

          <button type="button" className="shortcut-card" onClick={() => onJumpToPaper(5)}>
            <div className="shortcut-card__top">
              <span className="badge badge--success">实验 4</span>
              <ArrowUpRight size={15} className="shortcut-card__arrow" aria-hidden="true" />
            </div>
            <strong className="shortcut-card__title">负反馈放大电路与 CSFB 拓展</strong>
            <span className="shortcut-card__meta num">17 题 · 开闭环对比 / 负载效应 / 浮地差测</span>
          </button>

          <button type="button" className="shortcut-card" onClick={() => onJumpToPaper(6)}>
            <div className="shortcut-card__top">
              <span className="badge badge--success">实验 5</span>
              <ArrowUpRight size={15} className="shortcut-card__arrow" aria-hidden="true" />
            </div>
            <strong className="shortcut-card__title">集成运放波形变换电路拆题</strong>
            <span className="shortcut-card__meta num">17 题 · 四片 741 级联 / 压摆率 / 思考题</span>
          </button>
        </div>

        <div className="quick-resources-row" aria-label="常用原件直达">
          <button
            type="button"
            className="btn btn--primary btn--sm"
            onClick={onJumpToTeacherPicked}
          >
            <Zap size={14} aria-hidden="true" />
            <span>★ 老师全部提问专练（40 题）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onJumpToPaper(3)}
          >
            <Target size={14} aria-hidden="true" />
            <span>实验 2 两级放大（19 题）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onJumpToPaper(4)}
          >
            <Layers size={14} aria-hidden="true" />
            <span>实验 3 差动直流（16 题）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onJumpToPaper(7)}
          >
            <BookOpen size={14} aria-hidden="true" />
            <span>仪器规范与误差分析（6 题）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={onJumpToMaterials}
          >
            <FileArchive size={14} aria-hidden="true" />
            <span>资料档案中心（{manifest?.totalFiles ?? 235} 份原件）</span>
          </button>
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={() => onOpenPptRef('lab5-slides.pdf', 1)}
          >
            <Presentation size={14} aria-hidden="true" />
            <span>实验 5 课件在线翻阅（17 页）</span>
          </button>
          <button
            type="button"
            className="btn btn--ghost btn--sm"
            onClick={() =>
              onOpenPdf({
                kind: 'pdf',
                pdfUrl: 'materials/reports/Lab4_Report.pdf',
                title: '实验4 正式实验报告（负反馈放大电路）',
                subtitle: 'Lab4_Report.pdf',
                pageNum: 1,
                totalPages: 10,
                docKey: 'report-lab4',
              })
            }
          >
            <FileText size={14} aria-hidden="true" />
            <span>实验 4 报告 PDF</span>
          </button>
          <button
            type="button"
            className="btn btn--ghost btn--sm"
            onClick={() =>
              onOpenPdf({
                kind: 'pdf',
                pdfUrl: 'materials/reports/Lab5_Report.pdf',
                title: '实验5 正式实验报告（集成运放波形变换电路）',
                subtitle: 'Lab5_Report.pdf',
                pageNum: 1,
                totalPages: 13,
                docKey: 'report-lab5',
              })
            }
          >
            <FileText size={14} aria-hidden="true" />
            <span>实验 5 报告 PDF</span>
          </button>
        </div>
      </section>

      {/* Section 1: 6 Vector SVG Mind Maps with Native ViewBox Zoom */}
      <section id="mindmap-section" className="fw-section no-print" aria-label="全课与分实验矢量思维导图">
        <div className="fw-section__head">
          <div>
            <h2 className="fw-section__title">全课与分实验矢量思维导图</h2>
            <p className="fw-section__sub">
              6 张锐角矢量 SVG，每个框格均可点击直达对应实验的原文定位与批注，支持滚轮缩放与拖拽平移。
            </p>
          </div>
          <span className="badge badge--accent num">6 张纯矢量 · {activeHotspots.length} 框可点</span>
        </div>

        <ScrollStrip role="tablist" ariaLabel="切换思维导图" className="fw-strip">
          {MIND_MAPS.map((m) => (
            <button
              key={m.id}
              type="button"
              role="tab"
              className={activeMapId === m.id ? 'chip chip--active' : 'chip'}
              aria-selected={activeMapId === m.id}
              onClick={() => setActiveMapId(m.id)}
            >
              {m.label}
            </button>
          ))}
        </ScrollStrip>

        <InteractiveMindMapStage
          src={`${baseUrl}mindmaps/${activeMap.file}`}
          alt={activeMap.caption}
          downloadName={activeMap.file}
          title={activeMap.label}
          subtitle={activeMap.caption}
          hotspots={activeHotspots}
          onSelectHotspot={onSelectMindMapNode}
        />

        <div className="mindmap-caption">
          <span>{activeMap.caption}</span>
          {activeMap.chapterId !== 'all' && (
            <div className="btn-group">
              <button
                type="button"
                className="btn btn--ghost btn--sm"
                onClick={() => onJumpToChapterCards(activeMap.chapterId)}
              >
                <BookOpen size={14} aria-hidden="true" />
                <span>本章精读</span>
              </button>
              <button
                type="button"
                className="btn btn--ghost btn--sm"
                onClick={() => onJumpToChapterProblems(activeMap.chapterId)}
              >
                <ClipboardCheck size={14} aria-hidden="true" />
                <span>本章真题</span>
              </button>
              <button
                type="button"
                className="btn btn--primary btn--sm"
                onClick={() => onJumpToChapterQuiz(activeMap.chapterId)}
              >
                <Layers size={14} aria-hidden="true" />
                <span>本章刷题</span>
              </button>
            </div>
          )}
        </div>
      </section>

      {/* Chapter Mastery Map */}
      <section className="fw-section no-print" aria-label="各实验掌握度分布">
        <div className="fw-section__head">
          <div>
            <h2 className="fw-section__title">各实验掌握热力图</h2>
            <p className="fw-section__sub">
              {hasAnyMasteryData
                ? '已按薄弱程度从低到高排序，优先攻克排在最前的实验模块。'
                : '尚未记录学习进度，可从实验 1 精读卡起步，或直接刷老师提问全集。'}
            </p>
          </div>
          {!hasAnyMasteryData && (
            <div className="btn-group">
              <button
                type="button"
                className="btn btn--primary btn--sm"
                onClick={() => onJumpToChapterCards('lab1')}
              >
                <span>从实验 1 精读卡开始</span>
                <ArrowRight size={14} aria-hidden="true" />
              </button>
              <button
                type="button"
                className="btn btn--secondary btn--sm"
                onClick={() => onJumpToPaper(1)}
              >
                <span>刷老师提问全集</span>
              </button>
            </div>
          )}
        </div>

        <div className="mastery-map">
          {chapterMasteryRows.map((row, idx) => {
            const tone = !row.started
              ? 'mastery-row__pct--idle'
              : row.overallPct >= 80
                ? 'mastery-row__pct--ok'
                : row.overallPct >= 40
                  ? 'mastery-row__pct--mid'
                  : 'mastery-row__pct--low';
            const isPriorityWeak = hasAnyMasteryData && idx === 0 && row.overallPct < 80;
            return (
              <div key={row.ch.id} className="mastery-row">
                <div className="mastery-row__name">
                  <div className="mastery-row__title-line">
                    <strong>
                      {row.ch.num <= 5 ? `实验${row.ch.num}` : '通用'} {row.ch.title}
                    </strong>
                    {isPriorityWeak && <span className="badge badge--warning">优先补强</span>}
                  </div>
                  <span className="mastery-row__stats num">
                    精读 {row.anchorsDone}/{row.anchorsTotal}
                    {row.probsTotal > 0 ? ` · 精讲 ${row.probsDone}/${row.probsTotal}` : ''}
                    {row.hasDirectQuiz && row.quizPct !== null ? ` · 刷题 ${row.quizPct}%` : ''}
                  </span>
                </div>
                <div className="mastery-row__bar-wrap">
                  <div className="mini-progress mini-progress--md">
                    <span
                      className={`mini-progress__fill ${tone}`}
                      style={{ width: row.started ? `${Math.max(4, row.overallPct)}%` : '0%' }}
                    />
                  </div>
                  <span className={`mastery-row__pct num ${tone}`}>
                    {row.started ? `${row.overallPct}%` : '未开始'}
                  </span>
                </div>
                <button
                  type="button"
                  className="btn btn--secondary btn--xs"
                  onClick={() => {
                    if (!row.started) onJumpToChapterCards(row.ch.id);
                    else if (row.weakestKind === 'cards') onJumpToChapterCards(row.ch.id);
                    else if (row.weakestKind === 'problems') onJumpToChapterProblems(row.ch.id);
                    else onJumpToChapterQuiz(row.ch.id);
                  }}
                >
                  <span>{row.started ? row.weakestLabel : '开始该模块'}</span>
                  <ArrowRight size={13} aria-hidden="true" />
                </button>
              </div>
            );
          })}
        </div>
      </section>

      {/* Section 2: Chapter Blueprint Cards */}
      <section className="fw-section print-section" aria-label="分实验知识框架蓝图">
        <div className="fw-section__head">
          <div>
            <h2 className="fw-section__title">分实验蓝图与高频公式</h2>
            <p className="fw-section__sub">
              逐实验汇总核心电路结构、必背公式与实测排错提醒，一键联动精读、精讲、刷题、课件与报告源码。
            </p>
          </div>
        </div>

        <div className="blueprint-grid">
          {RENDERED_CHAPTER_BLUEPRINTS.map((bp) => {
            const ch = chapters.find((c) => c.id === bp.chapterId);
            const st = chapterStats[bp.chapterId] ?? { cards: 0, problems: 0 };
            return (
              <article key={bp.chapterId} className="blueprint-card">
                <header className="blueprint-card__head">
                  <div className="blueprint-card__title-group">
                    <span className="blueprint-card__eyebrow">{bp.layerTag}</span>
                    <h3 className="blueprint-card__title">
                      {ch && ch.num <= 5 ? `实验 ${ch.num} ` : ''}
                      {ch?.title}
                    </h3>
                  </div>
                  <span className="badge num">
                    {st.cards} 卡 · {st.problems} 精讲
                  </span>
                </header>

                <ul className="blueprint-list">
                  {bp.sectionsHtml.map((html, idx) => (
                    <li key={idx} dangerouslySetInnerHTML={{ __html: html }} />
                  ))}
                </ul>

                <div className="blueprint-formulas">
                  <div className="blueprint-formulas__label">高频公式与定量结论</div>
                  {bp.formulasHtml.map((html, idx) => (
                    <div
                      key={idx}
                      className="blueprint-formula-line"
                      dangerouslySetInnerHTML={{ __html: html }}
                    />
                  ))}
                </div>

                <div className="callout callout--warning">
                  <AlertTriangle size={15} className="callout__icon" aria-hidden="true" />
                  <div className="callout__body">
                    <strong>实验排错与易错点：</strong>
                    <span dangerouslySetInnerHTML={{ __html: bp.examTrapsHtml }} />
                  </div>
                </div>

                <footer className="blueprint-actions">
                  <button
                    type="button"
                    className="btn btn--ghost btn--xs"
                    onClick={() => onJumpToChapterCards(bp.chapterId)}
                  >
                    <BookOpen size={13} aria-hidden="true" />
                    <span>实验精读</span>
                  </button>
                  {st.problems > 0 && (
                    <button
                      type="button"
                      className="btn btn--ghost btn--xs"
                      onClick={() => onJumpToChapterProblems(bp.chapterId)}
                    >
                      <ClipboardCheck size={13} aria-hidden="true" />
                      <span>报告精讲</span>
                    </button>
                  )}
                  <button
                    type="button"
                    className="btn btn--ghost btn--xs btn--ghost-accent"
                    onClick={() => onJumpToChapterQuiz(bp.chapterId)}
                  >
                    <Layers size={13} aria-hidden="true" />
                    <span>实验刷题</span>
                  </button>
                  <button
                    type="button"
                    className="btn btn--ghost btn--xs"
                    onClick={() => onOpenPptRef(bp.pptFile, 1)}
                  >
                    <Presentation size={13} aria-hidden="true" />
                    <span>看课件</span>
                  </button>
                  <button
                    type="button"
                    className="btn btn--ghost btn--xs"
                    onClick={() => onJumpToReaderDoc(bp.textbookDoc, false)}
                  >
                    <Search size={13} aria-hidden="true" />
                    <span>查原文</span>
                  </button>
                </footer>
              </article>
            );
          })}
        </div>
      </section>

      {/* Section 3: Reference Cheat-Sheet Tables */}
      <section className="fw-section print-section" aria-label="五大实验参数与负反馈运放速查表">
        <div className="fw-section__head">
          <div>
            <h2 className="fw-section__title">五大实验参数与电路组态速查表</h2>
            <p className="fw-section__sub">实验 1–5 实测与仿真关键指标汇总，以及负反馈组态与运放功能级性能对照。</p>
          </div>
          <button
            type="button"
            className="btn btn--secondary btn--sm no-print"
            onClick={() => window.print()}
          >
            <Printer size={14} aria-hidden="true" />
            <span>打印 A4 速查纸</span>
          </button>
        </div>

        <div className="table-card">
          <div className="table-card__head">
            <h3>五大实验核心参数与实测/仿真总览</h3>
          </div>
          <div className="table-scroll">
            <table className="data-table">
              <thead>
                <tr>
                  <th>实验项目</th>
                  <th>核心拓扑结构</th>
                  <th>器件与供电</th>
                  <th>典型增益 / 输出指标</th>
                  <th>阻抗 / 关键特性</th>
                  <th>高频提问与报告要点</th>
                </tr>
              </thead>
              <tbody>
                {RENDERED_STRUCTURE_COMPARE_ROWS.map((r) => (
                  <tr key={r.struct}>
                    <td>
                      <strong>{r.struct}</strong>
                    </td>
                    <td dangerouslySetInnerHTML={{ __html: r.relationHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.storageHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.accessHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.mutateHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.examUseHtml }} />
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="table-card" style={{ marginTop: 'var(--space-5)' }}>
          <div className="table-card__head">
            <h3>负反馈组态与运放级联电路性能速查</h3>
          </div>
          <div className="table-scroll">
            <table className="data-table">
              <thead>
                <tr>
                  <th>电路组态 / 功能级</th>
                  <th>核心稳定或变换目标</th>
                  <th>输入电阻特性</th>
                  <th>输出电阻特性</th>
                  <th>对应实验模块</th>
                  <th>特征标签</th>
                  <th>实测与报告要点</th>
                </tr>
              </thead>
              <tbody>
                {RENDERED_SORT_COMPARE_ROWS.map((r) => (
                  <tr key={r.name}>
                    <td>
                      <strong>{r.name}</strong>
                    </td>
                    <td dangerouslySetInnerHTML={{ __html: r.avgHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.bestHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.worstHtml }} />
                    <td dangerouslySetInnerHTML={{ __html: r.spaceHtml }} />
                    <td>
                      <span className="badge badge--accent">{r.stable}</span>
                    </td>
                    <td dangerouslySetInnerHTML={{ __html: r.noteHtml }} />
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </div>
  );
}
