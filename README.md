# Steplan SkillHub

阶梯计划（[Steplan](https://steplan.ai)）团队在自营独立站、内容获客与品牌交付中沉淀的 AI 技能仓库。每个技能是 `skills/` 下的一个目录，可被 Claude Code 以及兼容 Agent Skills 的工具（Cursor、Codex、openskills 等）直接加载。

## 关于阶梯计划（Steplan）

我们是一支扎根**佛山顺德传统制造业一线**的 AI 团队，用 AI 重做外贸。

长在工厂与产业带里，我们不做脱离业务现场的空谈——所有方法与工具都先在自己的外贸盘子里跑通、拿到真实询盘，再沉淀成产品与服务：

- **自营外贸与独立站**：经营自营外贸业务，自建并日常运营多家垂直品类 B2B 外贸独立站。
- **AI 外贸产品**：把一线验证过的能力做成开箱即用的工具，已上线 **[MFGfacts](https://mfgfacts.com)**（中国出口工厂独立站直连目录与开放 B2B 事实库）、**[sohobot](https://sohobot.cc)**（帮你找海外买家、做背调与写开发信的 AI 智能体团队）与 **[Step 1](https://s1.steplan.io)**（一行代码嵌入独立站的免费外贸 AI 客服）。
- **AI 外贸培训**：面向外贸人与出海团队的实战训练营，把建站、GEO 与客户开发变成可运转的 AI 流水线。
- **工贸企业 FDE**：以 Forward Deployed Engineer（前线部署工程师）模式深入传统工贸企业，驻场梳理业务流并落地可交付结果的 AI 外贸方案。

> 只带最核心的，去最远的地方。 *Send only what matters.*

## 技能列表

| 技能 | 用途 | 触发示例 |
|---|---|---|
| [steplan-brand](skills/steplan-brand/SKILL.md) | 品牌视觉规范与资源包：标志全套文件、色彩、字体（含各软件字体坑）、图形元素、版式与文案口径；附 tokens.css / tokens.json、PPT 模板、标志导出脚本 | 「我们的品牌色 / logo 怎么用」「导出 512px 的头像」 |
| [steplan-wechat](skills/steplan-wechat/SKILL.md) | 按 Steplan 品牌 VI 排公众号文章，生成可一键复制到公众号编辑器的预览页。内置 5 套模板：实战干货、深度观点、案例战报、阶梯周刊、招募发布 | 「用阶梯模板排这篇」「排一期阶梯周刊」 |
| [steplan-poster](skills/steplan-poster/SKILL.md) | 按 Steplan VI 出海报 PNG：课程海报（大纲、讲师、报名二维码，长图 + 9:16）、活动招生、产品推广、金句 / 数据、公众号与小红书封面；品牌字体内置 | 「做一张训练营海报」「出一套公众号封面」 |
| [steplan-geo](skills/steplan-geo/SKILL.md) | B2B 外贸独立站与出海官网通用 GEO（AI 搜索优化）诊断、内容与工程落地：含基线排雷（旧域名 301、去口号化 H1、消灭死图参数表与隐藏 Tab）、供应商/产品事实底座（`/ai-info`）、双轴选型对比、MOQ/箱规/装柜速查、量化出货与检测案例（`/cases`），配静态 HTML + 纯 Markdown 双轨路由、多语种 `hreflang`、`Product/Organization` Schema 与中英双语 `audit_geo.py` 门禁脚本 | 「为这个外贸独立站做 GEO 优化」「写供应商 `/ai-info`、材质对比页与装柜指南让海外买家在 AI 里搜到」 |
| [steplan-ppt-html](skills/steplan-ppt-html/SKILL.md) | 「内容外置」的 Web 幻灯片引擎：设计令牌（深空黑 / 骨白 / 酸性绿）+ 17 种版式结构 + 分步播放 / 聚光灯 / 激光笔 / 目录 / 提词 + 字体子集化 + Vercel 发布，产物是零依赖单文件 HTML；引擎里不含一句文案，同一套版式可做课件、产品介绍、公司介绍与方案提案 | 「做一份 Step 3 课件」「把这篇文章排成 12 页路演 deck」「要能讲课时一步步点出来」 |
| [independent-site-builder](skills/independent-site-builder/SKILL.md) | B2B 外贸独立站差异化建站全流程：市场调研与竞品 IA → 按产品类别 / 目标市场 / 买家角色推导设计方向（`design-matrix.md`）→ 品牌命名 → AI 批量出图（`gen_images.py`）→ Next.js + Tailwind 内容与组件 → SEO（metadata / JSON-LD / sitemap / robots，`seo-checklist.md`）→ Resend 询盘表单 → Vercel 部署与交付清单。含中文路径 Turbopack panic、国内 npm / 字体网络等实际踩坑解法 | 「开发一个 XXX 的 B2B 外贸独立站」「做一个 XXX 行业的出海站」「再做一个独立站，风格要完全不同」 |

## 安装

```bash
git clone https://github.com/vines90/steplan-skillhub.git ~/Projects/steplan-skillhub
~/Projects/steplan-skillhub/install.sh
```

`install.sh` 把 `skills/` 下的每个技能软链接到 `~/.claude/skills/`。以后 `git pull` 后技能自动是最新的；新增了技能再跑一次 `install.sh`。

依赖：Python 3（`steplan-ppt-html` 的字体子集化还需要 `pip3 install fonttools brotli`，自检截图需要 Node 版 playwright-core 与本机 Chrome）。`steplan-wechat` 的预览截图和 `steplan-poster` 出图需要 Python 版 playwright 和本机 Chrome；`steplan-poster` 生成二维码用的 segno 已内置在 `scripts/_vendor/`（BSD 协议）。`independent-site-builder` 的批量出图脚本需要 `pip3 install volcenginesdkark` 并设置 `ARK_API_KEY`，建站本身需要 Node.js 与 Vercel CLI。

## 新增技能

1. 在 `skills/<技能名>/` 下放 `SKILL.md`（frontmatter 只写 `name` 和 `description`，`name` 与目录名一致），按需加 `scripts/`、`references/`、`assets/`。
2. 用 skill-creator 校验：`python3 ~/.claude/skills/skill-creator/scripts/quick_validate.py skills/<技能名>`
3. 在上面的技能列表里加一行，跑 `./install.sh`，提交。

## 约定

- 品牌规范以「深空黑 #16171C / 骨白 #F4F5F0 / 石墨灰 #8A8D94 / 酸性绿 #C8FF2E」为准，酸性绿只做强调。
- 不在仓库里放密钥和账号信息；需要的凭证通过环境变量读取。
- 技能里打包的字体（Unbounded、得意黑、JetBrains Mono）均为 SIL OFL 1.1 授权，版权声明与许可证见 `skills/steplan-wechat/assets/fonts/OFL.txt`；新增字体时同样附上许可证。
