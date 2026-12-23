import { useState } from 'react';
import { ExternalLink, Image as ImageIcon } from 'lucide-react';
import type { DiagramType } from '../types';

const BASE_URL = import.meta.env.BASE_URL || '/';
const matUrl = (rel: string) => `${BASE_URL}${rel.replace(/^\/+/, '')}`;

interface CircuitAsset {
  id: string;
  tabLabel: string;
  src: string;
  caption: string;
  alt: string;
}

interface DiagramSpec {
  title: string;
  badge: string;
  assets: CircuitAsset[];
}

const DIAGRAM_CATALOG: Record<DiagramType, DiagramSpec> = {
  lab1_ce_qpoint: {
    title: '实验 1 · 共射单管放大电路 Multisim 原理图与空载实测波形',
    badge: 'Lab 1 · 9013 / 2N2222A',
    assets: [
      {
        id: 'sch',
        tabLabel: '原理图',
        src: 'materials/sim-figures/lab1/Lab1_01_CE_On_NoLoad_sch.png',
        caption: '接入 CE=100μF、空载 Multisim 14.3 无导线交叉原理图（VCC=+12V）',
        alt: '实验1 接入CE空载原理图',
      },
      {
        id: 'osc',
        tabLabel: '示波器波形',
        src: 'materials/sim-figures/lab1/Lab1_01_CE_On_NoLoad_osc.png',
        caption: '输入 79.88 mVpp，输出 1.623 Vpp 反相放大（|Au|=20.314）',
        alt: '实验1 接入CE空载波形',
      },
    ],
  },
  lab1_ce_compare: {
    title: '实验 1 · 接入 vs 断开旁路电容 CE 波形对比',
    badge: '老师必证题佐证',
    assets: [
      {
        id: 'off-osc',
        tabLabel: '断开 CE 波形',
        src: 'materials/sim-figures/lab1/Lab1_03_CE_Off_NoLoad_osc.png',
        caption: '断开 CE 空载输出骤降至 170.7 mVpp（|Au|=2.137，降 89.5%）',
        alt: '实验1 断开CE空载波形',
      },
      {
        id: 'off-sch',
        tabLabel: '断开 CE 原理图',
        src: 'materials/sim-figures/lab1/Lab1_03_CE_Off_NoLoad_sch.png',
        caption: '断开 CE 后未旁路射极电阻增至 Re1+Re2=1.1kΩ',
        alt: '实验1 断开CE空载原理图',
      },
      {
        id: 'on-load',
        tabLabel: '接入 CE 带载',
        src: 'materials/sim-figures/lab1/Lab1_02_CE_On_Loaded_2p4k_osc.png',
        caption: '接入 CE 带载 2.4kΩ 输出 813.4 mVpp（|Au|=10.183，减半）',
        alt: '实验1 接入CE带载波形',
      },
    ],
  },
  lab1_ri_ro: {
    title: '实验 1 · B 端串联电阻法测输入电阻 Ri',
    badge: 'Rs = 5.1 kΩ',
    assets: [
      {
        id: 'ri-osc',
        tabLabel: '接 CE 测 Ri',
        src: 'materials/sim-figures/lab1/Lab1_05_Ri_CE_On_osc.png',
        caption: 'Us 与 Ui 同相分压，接入 CE 时仿真 Ri=6.943 kΩ（实测 5.900 kΩ）',
        alt: '实验1 接CE测Ri波形',
      },
      {
        id: 'ri-off',
        tabLabel: '断 CE 测 Ri',
        src: 'materials/sim-figures/lab1/Lab1_06_Ri_CE_Off_osc.png',
        caption: '断开 CE 时仿真 Ri 升至 9.189 kΩ（+32.3%），逼近 Rb=9.56 kΩ',
        alt: '实验1 断CE测Ri波形',
      },
    ],
  },
  lab1_distortion: {
    title: '实验 1 · 饱和失真（底部削平）vs 截止失真（顶部削平）',
    badge: '240 mVpp 带载验证',
    assets: [
      {
        id: 'sat',
        tabLabel: '饱和失真',
        src: 'materials/sim-figures/lab1/Lab1_07_Distortion_Saturation_osc.png',
        caption: 'Rb1 减至 22kΩ 抬高 Q 点（UCEQ=1.03V），共射输出负半周底部削平于 -1.008V',
        alt: '实验1 饱和失真波形',
      },
      {
        id: 'cut',
        tabLabel: '截止失真',
        src: 'materials/sim-figures/lab1/Lab1_08_Distortion_Cutoff_osc.png',
        caption: 'Rb1 增至 160kΩ 压低 Q 点（ICQ=0.22mA），共射输出正半周顶部削平于 +0.302V',
        alt: '实验1 截止失真波形',
      },
    ],
  },
  lab2_dual_qpoint: {
    title: '实验 2 · 两级阻容耦合放大电路空载原理图与总输出',
    badge: 'VCC = 12.02 V',
    assets: [
      {
        id: 'sch',
        tabLabel: '两级原理图',
        src: 'materials/sim-figures/lab2/Lab2_01_NoLoad_Uo_sch.png',
        caption: '双 2N2222A 两级阻容耦合电路，跨级反馈保持断开',
        alt: '实验2 空载原理图',
      },
      {
        id: 'osc',
        tabLabel: '总输出同相波形',
        src: 'materials/sim-figures/lab2/Lab2_01_NoLoad_Uo_osc.png',
        caption: '两级连续反相得总输出同相（仿真 |Au|=105.175，实测 +101.523）',
        alt: '实验2 空载总输出波形',
      },
    ],
  },
  lab2_cascade: {
    title: '实验 2 · 级间输出 Uo1 与带载 1.8 kΩ 衰减对比',
    badge: 'RL = 1.8 kΩ',
    assets: [
      {
        id: 'uo1',
        tabLabel: '第一级 Uo1 波形',
        src: 'materials/sim-figures/lab2/Lab2_02_NoLoad_Uo1_osc.png',
        caption: '计入第二级输入电阻 Ri2=8.66kΩ 加载，第一级反相输出 195.2 mVpp',
        alt: '实验2 第一级Uo1波形',
      },
      {
        id: 'load',
        tabLabel: '带载 1.8kΩ 波形',
        src: 'materials/sim-figures/lab2/Lab2_03_Loaded_1p8k_osc.png',
        caption: '带载 1.8kΩ 后末级增益降至 -6.545，总增益下降 52.45%（实测降 51.46%）',
        alt: '实验2 带载1.8kΩ波形',
      },
    ],
  },
  lab2_gain1p5x: {
    title: '实验 2 拓展题 · E1-GND 接 316Ω+100μF 实现 1.502 倍增益',
    badge: 'Q 点不变 · 极值对称',
    assets: [
      {
        id: 'sch',
        tabLabel: '改进原理图',
        src: 'materials/sim-figures/lab2/Lab2_04_Gain1p5x_BoardLegal_E1_GND_sch.png',
        caption: '严格遵守板端插孔限制：仅在 E1 与 GND 间并联 Rg=316Ω 串 Cg=100μF',
        alt: '实验2 1.5倍改进原理图',
      },
      {
        id: 'osc',
        tabLabel: '最大/最小值波形',
        src: 'materials/sim-figures/lab2/Lab2_04_Gain1p5x_BoardLegal_E1_GND_osc.png',
        caption: '游标 T1=+1.992V、T2=-2.027V、ΔUo=4.020Vpp（1.503×），正负高度对称无失真',
        alt: '实验2 1.5倍改进波形',
      },
    ],
  },
  lab3_zero: {
    title: '实验 3 · 差动直流放大电路双尾部镜像对称原理图',
    badge: '±12 V 双电源',
    assets: [
      {
        id: 'v3',
        tabLabel: 'V3 恒流源尾',
        src: 'materials/sim-figures/lab3/Lab3_V3_DC_Zero_sch.png',
        caption: 'V3 恒流源尾镜像原理图（Rp 中点 250Ω/250Ω，静态 UC1=UC2=6.261V）',
        alt: '实验3 V3尾直流零输入原理图',
      },
      {
        id: 're1',
        tabLabel: 'Re1=10kΩ 尾',
        src: 'materials/sim-figures/lab3/Lab3_Re1_DC_Zero_sch.png',
        caption: 'Re1=10kΩ 公共射极尾镜像原理图（静态 UC1=UC2=6.405V）',
        alt: '实验3 Re1尾直流零输入原理图',
      },
    ],
  },
  lab3_cmrr: {
    title: '实验 3 · V3 恒流源尾 vs Re1 尾结构与共模抑制对照',
    badge: 'CMRR 提升 350 倍',
    assets: [
      {
        id: 'v3',
        tabLabel: 'V3 恒流源结构',
        src: 'materials/sim-figures/lab3/Lab3_V3_DC_Zero_sch.png',
        caption: 'V3 单端共模增益压低至 -0.00140，单端 CMRR 达 11689（81.36 dB）',
        alt: '实验3 V3恒流源原理图',
      },
      {
        id: 're1',
        tabLabel: 'Re1 电阻尾结构',
        src: 'materials/sim-figures/lab3/Lab3_Re1_DC_Zero_sch.png',
        caption: 'Re1 尾单端共模增益 -0.4903，单端 CMRR 仅 33.2（30.42 dB）',
        alt: '实验3 Re1尾原理图',
      },
    ],
  },
  lab3_ac_div: {
    title: '实验 3 · 1 kHz 交流单端 50Ω/510Ω 分压与单端反相放大',
    badge: '150 mVpp -> 136.2 mVpp',
    assets: [
      {
        id: 'osc',
        tabLabel: 'V3 尾交流波形',
        src: 'materials/sim-figures/lab3/Lab3_V3_AC_1kHz_osc.png',
        caption: '板端实际输入 136.41 mVpp，输出 2.2657 Vpp，Au1=-16.61（实测 -16.63）',
        alt: '实验3 V3尾交流波形',
      },
      {
        id: 'sch',
        tabLabel: '含 50Ω 源内阻电路',
        src: 'materials/sim-figures/lab3/Lab3_V3_AC_1kHz_sch.png',
        caption: '计入 AFG1022 内阻 Rs=50Ω 与基极电阻 Rb1=510Ω 串联分压',
        alt: '实验3 V3尾交流原理图',
      },
    ],
  },
  lab4_vsfb: {
    title: '实验 4 · 电压串联负反馈开闭环带载波形对比',
    badge: 'Ro 降幅 92.25%',
    assets: [
      {
        id: 'cl-load',
        tabLabel: '闭环带载 1993Ω',
        src: 'materials/sim-figures/lab4/Lab4_04_CL_Loaded_1993_osc.png',
        caption: '闭环带载保持率达 93.17%（仿真 92.56%），闭环输出电阻仅 146.1 Ω',
        alt: '实验4 闭环带载波形',
      },
      {
        id: 'ol-load',
        tabLabel: '开环带载 1993Ω',
        src: 'materials/sim-figures/lab4/Lab4_02_OL_Loaded_1993_osc.png',
        caption: '开环带载保持率仅 51.37%（仿真 50.09%），开环输出电阻 1886.8 Ω',
        alt: '实验4 开环带载波形',
      },
      {
        id: 'cl-sch',
        tabLabel: '闭环原理图',
        src: 'materials/sim-figures/lab4/Lab4_04_CL_Loaded_1993_sch.png',
        caption: '跨级 Rf=2kΩ、Cf=10μF 回接第一级发射极 E1',
        alt: '实验4 闭环原理图',
      },
    ],
  },
  lab4_loading: {
    title: '实验 4 · 闭环空载原理图与 2.2 kΩ 反馈负载修正验证',
    badge: '理论误差 -0.87%',
    assets: [
      {
        id: 'cl-nl',
        tabLabel: '闭环空载波形',
        src: 'materials/sim-figures/lab4/Lab4_03_CL_NoLoad_osc.png',
        caption: '闭环空载仿真 Auf=9.308（实测 9.204），计入 2.2kΩ 反馈负载后理论 9.124',
        alt: '实验4 闭环空载波形',
      },
      {
        id: 'ol-nl',
        tabLabel: '开环空载波形',
        src: 'materials/sim-figures/lab4/Lab4_01_OL_NoLoad_osc.png',
        caption: '开环空载仿真 Au=105.396（实测 99.412）',
        alt: '实验4 开环空载波形',
      },
    ],
  },
  lab4_csfb: {
    title: '实验 4 拓展题 · 电流串联初版（1.637）vs 修正版（2.0024）',
    badge: '老师预告双假设失效',
    assets: [
      {
        id: 'fix-sch',
        tabLabel: '修正版原理图',
        src: 'materials/sim-figures/lab4/Lab4_06_CSFB_Corrected_Gain2_sch.png',
        caption: 'Ce2 上移全旁路 E2 + Re1=970Ω/R\'e1=830Ω，RL 浮地串接 D 与 Cf 之间',
        alt: '实验4 电流串联修正原理图',
      },
      {
        id: 'fix-osc',
        tabLabel: '修正版波形 (2.003×)',
        src: 'materials/sim-figures/lab4/Lab4_06_CSFB_Corrected_Gain2_osc.png',
        caption: '差分跨测 uL=uD-uFB 得 40.39 mVpp，|Auf|=2.0024（+0.12%），Rof=171.1kΩ',
        alt: '实验4 电流串联修正波形',
      },
      {
        id: 'naive-osc',
        tabLabel: '初版偏低 (1.637×)',
        src: 'materials/sim-figures/lab4/Lab4_05_CSFB_Naive_Initial_osc.png',
        caption: '初选 Re1=1kΩ 时因深度负反馈破坏与 ie1 不可忽略，实得仅 1.637（偏低 18.1%）',
        alt: '实验4 电流串联初版波形',
      },
    ],
  },
  lab5_arch: {
    title: '实验 5 · 四运放方案 C 整机级联原理图与四通道同步波形',
    badge: '4×UA741CD · 误差 <1%',
    assets: [
      {
        id: 'sch',
        tabLabel: '四运放整机原理图',
        src: 'materials/sim-figures/lab5/Lab5_04_Full_Cascaded_UO2_UO3_sch.png',
        caption: 'U1 过零双向限幅 + U2 同相搬移 + U3 实用反相积分 + U4 反相翻转搬移（无导线交叉）',
        alt: '实验5 四运放级联原理图',
      },
      {
        id: 'all4',
        tabLabel: '四通道同步对比',
        src: 'materials/sim-figures/lab5/Lab5_04_All4_Channels_Combined.png',
        caption: '红 IN ±3V、品红 UO1 ±6V、绿 UO2 0–10V、蓝 UO3 0–6V 正半周上升同步实测',
        alt: '实验5 四通道波形图',
      },
      {
        id: 'osc',
        tabLabel: 'UO2/UO3 实时游标',
        src: 'materials/sim-figures/lab5/Lab5_04_Full_Cascaded_UO2_UO3_osc.png',
        caption: '蓝 UO3 极值游标 +0.096 ~ +6.046 V（-0.83%），斜边平直、相位精准',
        alt: '实验5 级联实时示波器波形',
      },
    ],
  },
  lab5_load: {
    title: '实验 5 · 输出带 2 kΩ 负载整机原理图与实时示波器波形',
    badge: '级间与带载验证',
    assets: [
      {
        id: 'sch',
        tabLabel: '带载原理图',
        src: 'materials/sim-figures/lab5/Lab5_06_Full_Cascaded_LoadTest_sch.png',
        caption: 'UO2 与 UO3 输出端同时接入 2kΩ 负载电阻（R15=R16=2kΩ）',
        alt: '实验5 带载原理图',
      },
      {
        id: 'osc',
        tabLabel: '带载示波器波形',
        src: 'materials/sim-figures/lab5/Lab5_06_Full_Cascaded_LoadTest_osc.png',
        caption: '深度负反馈维持 Rof≪1Ω，带 2kΩ 负载时 UO2 与 UO3 幅值与线性度稳定',
        alt: '实验5 带载示波器波形',
      },
    ],
  },
  lab5_qa: {
    title: '实验 5 · 第二级同相搬移与第一级双向稳压限幅规范电路',
    badge: '规范拓扑对照思考题',
    assets: [
      {
        id: 's1',
        tabLabel: '第一级双向限幅',
        src: 'materials/sim-figures/lab5/Lab5_01_Stage1_Comparator_sch.png',
        caption: '固定 ±12V 供电 + R3=510Ω + 双向 1N4733A 稳压限幅，无需调电源轨',
        alt: '实验5 第一级原理图',
      },
      {
        id: 's2',
        tabLabel: '第二级共地求和',
        src: 'materials/sim-figures/lab5/Lab5_02_Stage2_LevelShift_sch.png',
        caption: '利用系统共地 +12V 经电阻网络引入同相端安全搬移，杜绝外部电压源短路或浮地冲突',
        alt: '实验5 第二级原理图',
      },
    ],
  },
};

export function DiagramRenderer({ type }: { type?: DiagramType }) {
  const [activeIdx, setActiveIdx] = useState(0);
  if (!type) return null;
  const spec = DIAGRAM_CATALOG[type];
  if (!spec || spec.assets.length === 0) return null;
  const asset = spec.assets[Math.min(activeIdx, spec.assets.length - 1)];
  const fullSrc = matUrl(asset.src);

  return (
    <figure className="diagram-card diagram-card--dual">
      <div className="diagram-card__head">
        <div className="diagram-card__title-wrap">
          <span>{spec.title}</span>
          <span className="tag tag--accent">{spec.badge}</span>
        </div>
        {spec.assets.length > 1 && (
          <div className="btn-group" data-capture-ignore="true">
            {spec.assets.map((item, idx) => (
              <button
                key={item.id}
                type="button"
                className={idx === activeIdx ? 'chip chip--active chip--sm' : 'chip chip--sm'}
                onClick={() => setActiveIdx(idx)}
              >
                <ImageIcon size={12} aria-hidden="true" />
                <span>{item.tabLabel}</span>
              </button>
            ))}
          </div>
        )}
      </div>
      <div className="diagram-card__body" style={{ textAlign: 'center', padding: '12px' }}>
        <img
          src={fullSrc}
          alt={asset.alt}
          style={{ maxWidth: '100%', maxHeight: '420px', height: 'auto', display: 'inline-block', border: '1px solid var(--color-border)' }}
        />
      </div>
      <figcaption className="diagram-card__caption" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
        <span>{asset.caption}</span>
        <a
          href={fullSrc}
          target="_blank"
          rel="noopener noreferrer"
          className="btn btn--ghost btn--xs"
          data-capture-ignore="true"
        >
          <ExternalLink size={12} aria-hidden="true" />
          <span>新窗口看原图</span>
        </a>
      </figcaption>
    </figure>
  );
}
