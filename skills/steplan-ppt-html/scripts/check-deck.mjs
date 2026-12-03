#!/usr/bin/env node
/**
 * 课件自检 · check-deck.mjs
 * ---------------------------------------------------------------
 * 逐个幻灯片做三件事，任何一条不过就该修：
 *   1. 控制台零报错、零警告
 *   2. 内容不溢出画布、不与页脚压字
 *   3. 每页截图存档，并拼成一张总览图方便肉眼扫
 *
 * 用法：
 *   node check-deck.mjs <index.html> [--shots <输出目录>] [--width 1920] [--height 1080]
 *
 * 依赖 Playwright Core（任选一种方式提供）：
 *   export PLAYWRIGHT_CORE=/path/to/node_modules/playwright-core
 *   或全局已装 playwright-core / playwright
 */
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const require = createRequire(import.meta.url);

function loadPlaywright() {
  const candidates = [
    process.env.PLAYWRIGHT_CORE,
    'playwright-core',
    'playwright'
  ].filter(Boolean);
  for (const c of candidates) {
    try { return require(c); } catch { /* 继续试下一个 */ }
  }
  console.error('找不到 Playwright。请安装：npm i -g playwright-core，或设置 PLAYWRIGHT_CORE 环境变量。');
  process.exit(1);
}

function findChrome() {
  const { chromium } = loadPlaywright();
  return chromium;
}

const args = process.argv.slice(2);
const html = args.find((a) => !a.startsWith('--'));
if (!html) {
  console.error('用法：node check-deck.mjs <index.html> [--shots dir] [--width 1920] [--height 1080]');
  process.exit(1);
}
const getFlag = (name, def) => {
  const i = args.indexOf(name);
  return i >= 0 && args[i + 1] ? args[i + 1] : def;
};
const W = Number(getFlag('--width', 1920));
const H = Number(getFlag('--height', 1080));
const OUT = getFlag('--shots', path.join(path.dirname(path.resolve(html)), '_check'));

fs.mkdirSync(OUT, { recursive: true });

const { chromium } = loadPlaywright();
const executablePath = process.env.CHROME_PATH
  || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const browser = await chromium.launch({
  executablePath: fs.existsSync(executablePath) ? executablePath : undefined,
  headless: true
});
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });

const problems = [];
page.on('console', (m) => {
  if (m.type() === 'error' || m.type() === 'warning') problems.push(`[${m.type()}] ${m.text().slice(0, 200)}`);
});
page.on('pageerror', (e) => problems.push(`[pageerror] ${e.message}`));

await page.goto(pathToFileURL(path.resolve(html)).href, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);

// 进入"终态模式"：数字类动画直接落终值，逐页截图才可信
await page.evaluate(() => { window.__deckSettleMode = true; });

// 冻结动效：截图与几何测量都必须在"静止终态"下进行，
// 否则会拍到入场动画中途（半透明、错位、上一页还没滑走）
await page.addStyleTag({
  content: `
    *, *::before, *::after {
      animation-duration: 0s !important;
      animation-delay: 0s !important;
      transition-duration: 0s !important;
      transition-delay: 0s !important;
    }
    .slide.leaving { visibility: hidden !important; opacity: 0 !important; }
  `
});

const total = await page.evaluate(() => document.querySelectorAll('.slide').length);
if (!total) {
  console.error('❌ 没有渲染出任何幻灯片：检查 slides-data.js 是否定义了 window.STEPLAN_SLIDES');
  await browser.close();
  process.exit(1);
}

const layout = [];
for (let i = 0; i < total; i++) {
  await page.evaluate((idx) => {
    window.goToSlide(idx, true);
    if (typeof window.__deckSettle === 'function') window.__deckSettle();
  }, i);
  await page.waitForTimeout(90);
  const info = await page.evaluate(() => {
    const el = document.querySelector('.slide.active');
    const label = el.getAttribute('data-screen-label') || '?';
    const probs = [];
    el.querySelectorAll('img').forEach((img) => {
      if (!img.complete || img.naturalWidth === 0) probs.push(`图片加载失败：${img.getAttribute('src')}`);
    });
    if (el.scrollHeight > 1082 || el.scrollWidth > 1922) {
      probs.push(`内容溢出：${el.scrollWidth}×${el.scrollHeight}`);
    }
    const body = el.querySelector('.slide-body');
    const chrome = el.querySelector('.page-chrome');
    if (body && chrome) {
      const cTop = chrome.getBoundingClientRect().top;
      Array.from(body.children).forEach((ch) => {
        const r = ch.getBoundingClientRect();
        if (r.bottom > cTop - 4) probs.push(`与页脚重叠：.${ch.className.split(' ')[0]}`);
      });
    }
    return { label, probs };
  });
  if (info.probs.length) layout.push({ slide: i + 1, ...info });
  const n = String(i + 1).padStart(2, '0');
  await page.screenshot({ path: path.join(OUT, `s-${n}.png`) });
}

await browser.close();

// 输出结论
const ok = problems.length === 0 && layout.length === 0;
console.log(`共 ${total} 页，截图目录：${OUT}`);
if (problems.length) {
  console.log('\n控制台问题：');
  problems.forEach((p) => console.log('  ✗ ' + p));
} else {
  console.log('控制台：✓ 零报错零警告');
}
if (layout.length) {
  console.log('\n版式问题：');
  layout.forEach((l) => console.log(`  ✗ P${l.slide} ${l.label}：${l.probs.join('；')}`));
} else {
  console.log('版式：✓ 无溢出、无压页脚');
}

// 拼总览图（有 ImageMagick 就拼，没有就提示手动看）
try {
  const { execFileSync } = await import('node:child_process');
  const sheet = path.join(OUT, '总览.png');
  execFileSync('magick', ['montage', path.join(OUT, 's-*.png'), '-tile', '4x', '-geometry', '480x270+8+8', '-background', '#0B0C0F', sheet]);
  console.log('总览图：' + sheet);
} catch {
  console.log('（未安装 ImageMagick，跳过总览图拼接；直接看 s-*.png 即可）');
}

process.exit(ok ? 0 : 1);
