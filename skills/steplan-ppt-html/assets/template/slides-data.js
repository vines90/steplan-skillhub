/**
 * 内容 · slides-data.js
 * ---------------------------------------------------------------------------
 * 这个文件是**唯一**放内容的地方。引擎（index.html）不含任何一句文案，
 * 所有可见文字都来自这里；字段留空则该元素自动隐藏，不留空位。
 *
 * 一页 = 一个对象。type 决定版式，字段名是结构语义（items / rows / tiers），
 * 不是内容语义。17 种版式的完整字段契约见 references/layout-catalog.md。
 *
 * 下面 8 页是**结构演示**：只展示版式骨架与字段，不含任何业务内容。
 * 正式做文档时整份替换掉本文件即可。
 */
window.STEPLAN_SLIDES = [
  /* ── 骨架：封面 ───────────────────────────────────────────────── */
  {
    id: 1, chapter: '演示 · 骨架', label: '01 封面',
    type: 'cover', theme: 'dark',
    title: '文档主标题',
    badge: 'BADGE · 顶部标签',
    subtitle: '副标题：一句话说明这份文档给谁看、解决什么',
    meta: '左下角元信息 · 日期 / 版本 / 作者',
    notes: '提词可选：这一页讲什么、停留多久。'
  },

  /* ── 骨架：章节过渡 ───────────────────────────────────────────── */
  {
    id: 2, chapter: '演示 · 骨架', label: '02 章节页',
    type: 'section', theme: 'dark',
    secNo: '01',
    title: '第一部分：章节标题',
    desc: '章节页只放一句说明，不要在这一页堆要点。',
    notes: ''
  },

  /* ── 结构：三栏卡片 ───────────────────────────────────────────── */
  {
    id: 3, chapter: '演示 · 骨架', label: '03 三栏卡片',
    type: 'cards-3', theme: 'light',
    kicker: 'CARDS · 3',
    title: '三张卡片：并列的三个要点',
    items: [
      { no: '01', title: '卡片一标题', desc: '一句话结论，不超过两行。' },
      { no: '02', title: '卡片二标题', desc: '一句话结论，不超过两行。' },
      { no: '03', title: '卡片三标题', desc: '一句话结论，不超过两行。' }
    ],
    banner: '→  底部深色条：放这一页的唯一结论',
    notes: ''
  },

  /* ── 结构：对比 ───────────────────────────────────────────────── */
  {
    id: 4, chapter: '演示 · 骨架', label: '04 左右对比',
    type: 'compare-split', theme: 'light',
    kicker: 'COMPARE · 2',
    title: '左右对比：两个方案的差别',
    left: {
      tag: 'LEFT · 左侧标签', title: '左侧主张',
      items: ['左侧要点一，一行写完', '左侧要点二', '左侧要点三']
    },
    right: {
      tag: 'RIGHT · 右侧标签', title: '右侧主张',
      items: ['右侧要点一', '右侧要点二', '右侧要点三']
    },
    notes: ''
  },

  /* ── 结构：表格 ───────────────────────────────────────────────── */
  {
    id: 5, chapter: '演示 · 骨架', label: '05 表格',
    type: 'table', theme: 'light',
    kicker: 'TABLE',
    title: '表格：成行成列的数据才用表格',
    highlightCol: 3,
    headers: ['维度', '方案 A', '方案 B', '推荐'],
    rows: [
      ['指标一', '数值', '数值', '结论'],
      ['指标二', '数值', '数值', '结论'],
      ['指标三', '数值', '数值', '结论'],
      ['指标四', '数值', '数值', '结论']
    ],
    footnote: '* 脚注：口径说明 / 数据来源 / 免责声明',
    notes: ''
  },

  /* ── 结构：带数字的条形对比 ───────────────────────────────────── */
  {
    id: 6, chapter: '演示 · 骨架', label: '06 条形对比',
    type: 'bars-compare', theme: 'light',
    kicker: 'BARS',
    title: '条形对比：带权重的排序',
    cycleLabel: '周期：',
    rows: [
      { name: '选项一', cost: '成本 A', cycle: '1 周', trait: '一句话特征', score: 52, highlight: false },
      { name: '选项二', cost: '成本 B', cycle: '2 周', trait: '一句话特征', score: 64, highlight: false },
      { name: '选项三', cost: '成本 C', cycle: '当天', trait: '一句话特征', score: 94, highlight: true }
    ],
    figure: '1/10',
    figureKicker: 'TAKEAWAY',
    figureLabel: '右侧结论区标题',
    figureLines: ['右侧结论第一段。', '右侧结论第二段。'],
    notes: ''
  },

  /* ── 结构：流程 + 物料 ────────────────────────────────────────── */
  {
    id: 7, chapter: '演示 · 骨架', label: '07 流程与清单',
    type: 'pipeline-grid', theme: 'light',
    kicker: 'PIPELINE',
    title: '上方四步流转，下方五张卡片',
    flow: [
      { step: '01 步骤', detail: '这一步做什么' },
      { step: '02 步骤', detail: '这一步做什么' },
      { step: '03 步骤', detail: '这一步做什么' },
      { step: '04 步骤', detail: '这一步做什么' }
    ],
    items: [
      { abbr: 'A', name: '卡片一', desc: '说明文字。' },
      { abbr: 'B', name: '卡片二', desc: '说明文字。' },
      { abbr: 'C', name: '卡片三', desc: '说明文字。' },
      { abbr: 'D', name: '卡片四', desc: '说明文字。' },
      { abbr: 'E', name: '卡片五', desc: '说明文字。' }
    ],
    notes: ''
  },

  /* ── 骨架：收尾 ───────────────────────────────────────────────── */
  {
    id: 8, chapter: '演示 · 骨架', label: '08 收尾',
    type: 'closing-split', theme: 'dark',
    kicker: 'CLOSING',
    title: '收尾页：清单 + 下一步',
    checklistKicker: 'CHECKLIST',
    checklistHint: '可选：清单的用法说明，留空则只显示标题',
    deliverables: '可选：底部交付物 / 资质 / 备注，留空则整行隐藏',
    timeNum: '', timeUnit: '', timerLabel: '',
    items: ['第一条待办', '第二条待办', '第三条待办', '第四条待办'],
    nextStepKicker: 'NEXT STEP',
    nextStepTitle: '下一步标题',
    nextStepDesc: '下一步说明：谁在什么时间做什么。',
    sloganCn: '',
    sloganEn: '',
    notes: ''
  }
];
