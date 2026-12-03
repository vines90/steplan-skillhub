/**
 * 配置 · deck.config.js
 * ---------------------------------------------------------------------------
 * 只放"整份文档级别"的设置：品牌、语言、界面文案。
 * 一页页的内容全部在 slides-data.js，引擎（index.html）里没有任何文案。
 *
 * 不提供本文件也能跑，引擎内置了同一套默认值。
 */
window.STEPLAN_DECK = {
  // localStorage 命名空间：同域放多份文档时必须各不相同
  slug: 'deck',

  // 浏览器标签页标题（目录弹窗标题也用这个）
  title: '阶梯计划 · 演示文档',

  // 页脚右侧的层级代号，如 STEP 2 / PRODUCT / PROPOSAL
  code: 'DECK',

  // 页脚右侧站点
  site: 'steplan.ai',

  // 页脚左侧品牌名（留空则整块隐藏）
  brandCn: 'STEPLAN 阶梯计划',

  // 封面右上角标语
  brandEn: 'SEND ONLY WHAT MATTERS.',

  // 正文基础缩放，1 = 100%
  bodyScale: 1,

  /**
   * 界面文案（不是内容）：控制栏、提示、计时器等。
   * 换语言或换品牌调性时改这里，不用改引擎。
   * 只写想覆盖的键即可，其余走默认。
   */
  ui: {
    prev: '← 上一步',
    next: '下一步 →',
    build: '逐步播放 (B)',
    revealAll: '展开本页 (A)',
    laser: '激光笔 (L)',
    toc: '目录 (G)',
    notes: '备注 (N)',
    tweaks: '参数 (T)',
    full: '全屏 (F)',
    print: '导出 PDF'
  }
};
