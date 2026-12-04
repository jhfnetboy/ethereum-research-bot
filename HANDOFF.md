# 交接说明：以太坊研究日报（Ethereum Research Bot 交给 Topic-research-bot）

整理：2026-12-04（Asia/Bangkok UTC+7）。原 Ethereum Research Bot 的交接内容在这里存档，避免只留在聊天里。
自 2026-12-04 起由 Topic-research-bot 接手，规则不变。GitHub `jhfnetboy/ethereum-research-bot` 是唯一可信来源。

## 1. 例行任务

| 任务 | 时间（Asia/Bangkok） | 说明 |
|---|---|---|
| 以太坊日报 | 每天 08:30 | 中文、英文日报，卡片站，简报 JSON |
| X 名单每周微调 | 每周一 10:00 | 调整 `x_top100.csv`，记录在 `x_list_changelog.md` |

每日步骤见 [docs/daily-run.md](docs/daily-run.md)。

## 2. 写作规则

- 中文为主，网站中英双语（中文 /，英文 /en/）。专有名词保留英文，不用破折号。
- 不编造；每条都附链接和日期；时间用 UTC+7。日报开头写明覆盖时间窗。
- 去重：每天先读最近几份 reports/，覆盖“上一份日报到现在”的变化；延续性话题用“上期关注的某某有没有进展”衔接。没有单独的去重数据库。
- 配图：有真实配图就用，没有就用默认图，不要专门去找。

## 3. 重点话题（见 preferences.md）

- 账户：原生账户、合约账户、账户抽象（AA）相关 EIP / ERC 演进。
- 与账户相关的交易和 Gas：gas 上限、容量提升、重新定价。
- 隐私。
- 涉及交易和账户的基础设施变化。
- 其他动态照样跟踪，但写简短，侧重影响和用法。

## 4. X 名单

- `x_top100.csv` 是 Top 100 名单；`x_list_changelog.md` 记录每次调整；`data/` 是评分中间文件（`score.py`、`users.json`、`vposts*.json/txt`、`manual.txt`、`prev_top100.txt`、`x_candidates_cut.csv`）。
- 2026-11-30 的 v4 已标“名单已稳定”：连续两周只换 1 个。之后只在出现明显高信号的新账号，或名单里有人长期不发帖时才换人。
- 现有 X 工具不能列出 Vitalik 的 following；名单是替代方案（见 changelog v1）。
- 有调整才给用户发简短中文摘要；没有调整不发。

## 5. 发布

- 工作副本：普通 git clone `/workspace/ethereum-research-bot`。
- `bash site/publish.sh "日报 YYYY-MM-DD"`：pull --rebase，构建，密钥扫描，commit，push，部署到 Pages 项目 `ethereum-research-bot`。
- 简报 JSON（Sin90 规范，domain=`ethereum`）：`briefing/YYYY-MM-DD.json`，线上 `/briefing/YYYY-MM-DD.json` 与 `/briefing/latest.json`。
- 已停用：store 源目录加分离 git 目录 `/home/box/git/ethereum-research-bot.git` 加构建目录 `/home/box/build/ethereum-research-bot` 的镜像流程。

## 6. 已知问题

- `CLOUDFLARE_API_TOKEN` 偶发不注入：publish.sh 会先推送，令牌缺失时以退出码 3 结束并提示“pushed but not deployed”。之后重跑即可补部署（整站部署）。
- wrangler 缓存：盒子上 `/node_modules` 属于 root，publish.sh 会在 `site/` 下建本地 `node_modules`（已忽略）。
- 11-26、11-27 因账户用量用完没跑成，11-28 那期一并覆盖。
- 一年历史（2025-11-12 起）已全部回填。

## 7. 用户要求与禁止事项

- 先推送，再部署。
- 不要动 blog.mushroom.cv、Workers、route、DNS 或 zone 设置；不要把 token 放进 GitHub secrets；不要用 Cloudflare 的 Git 集成。
- 公开仓库里不能出现 token、secret 或 account ID（`site/docs/blog-ethereum-proxy.md` 里的账号名已隐去）。
- 每周保留约 20% 的用量余量。
- 日报送达：中文全文发在聊天里，长的拆成 2 条，附中英文卡片链接；当天动态少也发简短版；部署失败在末尾一句话说明。

## 8. 原 bot 提过、用户尚未回复的提议

- 2026-11-21 21:54（UTC+7）讲解 leanETH 之后，主动提议：专门给 leanVM 聚合，或 lean transactions 对钱包的影响，写一篇像理想账户那样的长文。用户没有回复。不要在用户点头前擅自开写并发布到站点。
- 2026-11-11 21:39（UTC+7）做完 ETHBEAT CROPS 徽章分析后，主动提议：看某个项目（例如 Safe）的完整评分，或评估把 CROPS 框架放进账户研究文章的评估部分。用户没有回复。

## 9. 存档文件

- `site/workers/ethereum-proxy.js`：blog.mushroom.cv/ethereum 反向代理的拟议草稿（默认不要部署）。
- `site/docs/blog-ethereum-proxy.md`：代理方案的只读调查笔记（Cloudflare 账号名已隐去）。
- `site/preview.png`：站点预览截图。
- `docs/handoff-from-ethereum-research-bot.md`：Ethereum Research Bot 2026-12-04 交接说明原文（文首有现行流程更正）。
- `docs/backfill-progress.md`：一年回填进度副本（原在旧 store 根目录 `backfill-work/progress.md`，未打进源目录 tar）。
- `docs/chat-archive/`：聊天里的长文分析原文（CROPS 徽章验证、leanETH 讲解、理想账户独立审稿），避免删除原 bot 后丢失。

## 10. 文件核对（2026-12-04，Asia/Bangkok UTC+7）

对照对象：交接包 `MANIFEST.txt`（1542 文件，25,311,794 字节）、包内 tar 解压结果、本仓库工作区，以及当时的 `origin/main`（`f7bf347`）。

- MANIFEST 与 tar：1542 项全部匹配，无缺失、无内容差异。
- 分类计数（MANIFEST / tar / git 已跟踪的源文件一致）：`site/data/*.json` 384，`reports/*.md`（中文顶层）384，`reports/en/*.md` 384，`site/assets/` 365，`site/articles/` 2（`ideal-account.zh.html` / `ideal-account.en.html`）。文章和配图原先就已在 git 中，无需补文件。
- MANIFEST 中的文件全部已在 git，没有「清单有、仓库缺」的项。
- 内容不同的 5 个文件，均保留 git 版本（今天有意改过，比 store/tar 新或更安全）：
  - `.gitignore`：从只收录 `site/` 与 `reports/` 的白名单，改为除构建产物、缓存和密钥外全部提交。
  - `site/publish.sh`：不再从 store 镜像到分离 git 目录和构建目录，改为直接在本 git clone 中 pull、构建、提交、推送、部署。
  - `site/README.md`：发布路径改为 `/workspace/ethereum-research-bot`，去掉旧 store / `GIT_DIR` / `BUILD_ROOT` 说明。
  - `site/build.py`：增加每日简报 JSON（`emit_briefing`，domain=`ethereum`）。
  - `site/docs/blog-ethereum-proxy.md`：tar 原文含 Cloudflare 账号名，git 版本已改成「Cloudflare 账号名已隐去」。不要把 tar 里的原文写回仓库。
- 核对当时 git 已跟踪、但不在 MANIFEST 里的文件（属于本仓库后来加的，不是缺口）：根目录 `HANDOFF.md`、`docs/daily-run.md`、`briefing/2026-12-04.json`、`site/emit_briefing.py`、`site/validate_briefing.py`。`site/dist/` 与 `__pycache__/` 只在工作区、已被 `.gitignore` 排除，未跟踪。
- 本次补进仓库的缺口：`docs/backfill-progress.md`、`docs/handoff-from-ethereum-research-bot.md`，以及本节与下一节对聊天记录的逐字核对。交接包本身（tar、MANIFEST、原 store 路径）只保存在接手方 store，不提交到公开仓库（tar 内含未隐去账号名的调查文档副本）。

## 11. 用户原话与一次性决定（已对照聊天记录）

以下均来自 Ethereum Research Bot（id `5d3dfcb9-7a14-480d-9f67-e0a14662c147`）与用户的对话，时间是 Asia/Bangkok（UTC+7）。引号内是用户原话。原 bot 交接说明里承认这些条目先前只根据摘要重建，现已逐字核对。

### 2026-11-11 建站、重点话题、发布流程

- 09:54:22，用户确定重点和边界：「我重点关注的是，合约账户（Native account,  contract Account）整体的EIP，ERC的进化路线，以及跟账户相关的交易，Gas，呃还有一些隐私，对，包括一些基础设施的变化和进化……当然，这不意味着其他的以太坊的变化我会略过去，但我不会更深入的研究。……blog域名转发，你就不要管了，我来去做就行了。你只要维护这个维护这个研究日报页面就可以了。」同时要求用一百到两百字介绍页面怎么生成、内容构成、抓取规律和研究来源，并附上建议新来源的邮箱 `jason@idoris.ai`（用户要求公开写在关于页，不是密钥）。
- 09:59:34，用户要求补充前一年研究（约 365 页），但「你先帮我补充十天的页面。……我review完之后呢，给你一些反馈和改进建议，然后向前倒追。……等沟通确定完之后，你按改进之后的再开始追溯前一年的。」同一条还要求：独立提交到 GitHub（在用户个人名下建仓库），「先进GitHub，再发布到DEV域名」；首页「只显示一周的，然后其他的就分页」。当时 bot 提议仓库先设成 private。
- 10:01:25，用户原话：「设置为公开」。仓库改为公开，公开前不得包含 token、密钥或 Cloudflare 账号 ID。
- 10:32:29，用户在看完前 10 天后给出改进：「你这段文字在首页没有居中，它太偏左了。你调整为居中。」用量：「倒推一年的话，我Grok的订阅够不够用？对你别给用完了。如果足够用，那你就这个，比如说给我剩百分之二十到三十也可以。然后去把这个倒推一年多的都都做了。对你先，你先倒推半年的吧，我看看结果。」双语：「这个首页内容和啊这个detail card页里边的细节能不能用，嗯，中文和英文？……包括我们title也一样的，兼容中文。和英文，希望这两个语言的搜索都能找到这个页面。」
- 15:22:25，半年回填（2026-05-11 至 2026-11-11，185 天）完成后，bot 停下来请用户看，并问配图要不要再补、是否继续往前。16:41:10 用户原话：「图就不用了。对我们主要要是信息，有图就配，没图就抓个默认的图片。对。然后你检查一下我们的Grok的订阅还有多少，还有几天，每天给我留百分之十，应该还有两天吧。你给我留百分之二十，剩下的都可以用掉。」随后继续补完一年（2025-11-12 起，365 天，进度见 `docs/backfill-progress.md`）。

### 理想账户文章、审稿范围

- 19:51:08，用户要求单独写一篇理想以太坊账户文章：「你能不能，基于我们当前的收集这些信息，以及信息源，去追踪一下，呃，给出一个理想的。理想的account，应该采用哪些技术？如何去构建？……单独建一个这个文章。然后你可以放在，放在首页的这个关于本页这里边。对，关于本页面，改为关于本站吧。」
- 20:22:43，审稿后的选项卡「要按审稿意见改文章吗？」，选项为「全部改，包括补充四个新部分 / 只修严重和中等问题 / 先不改」，用户选择「只修严重和中等问题」。bot 随后按此改完并上线（中英同步，未加新部分；提交 `8d5f3aa`）。
- 20:41:18，bot 说明有两项审稿意见没写进去：「跨链重放和重新委托时的存储冲突。这两点我在日报和这次核查中都找不到来源，按不编造的原则先放着了。」这一条已对照当时的送达文字，不是摘要转写。

### 归档页、首页「我的账户研究」、英文小标签「改」

- 21:05:02，用户原话：「https://ethereum-research-bot.pages.dev/en/archive/, 这个页面，你再规划一下，编剧几乎为零。对，你能不能聚中一点，好看？另外，把理想的账户这两个链接放在首页最上面卡片右侧:我的账户研究。」（「编剧」「聚中」是原用字。）
- 随后中文归档页一并调整，两种语言保持一致。21:09:24 bot 送达：归档页居中，两侧留边距，每个月一张卡片；「我还在顶部加了一排月份链接，点一下就能跳到对应月份，这个你没要求，不想要可以去掉。」首页顶部卡片右侧有「我的账户研究」，含中英文链接，手机上排到「关于本站」下面。用户之后没有要求去掉月份跳转。
- 同一条送达的末尾，bot 问：英文页面标题上方的小标签还是中文「以以太坊研究日报」，「要不要顺手改成英文？」21:28:34 用户只回了一个字：「改」。上文就是这条问句，不是别的修改方案。
- 21:31:32 已上线：英文页小标签改为 "Ethereum Research Daily"；浏览器标签页标题、语言切换按钮的悬停提示、账户研究卡片里的「中文版」字样也换成英文；中文页面没动。保留两处中文：右上角「中文」切换按钮（用目标语言来写）；每日页面的浏览器标签标题写成中英双语，便于两种语言的搜索都能找到。

### CROPS、leanETH，以及「修好」

- 21:39:01，用户原话：「https://ethbeat.org/crops/integrate/ ,您帮我分析一下这个：这个网页的标记 badge，这个徽章，它是验证你的项目具备哪些特征的，如何验证？」21:39:20 bot 做了完整分析（CROPS 四特征、链上 EAS 证明只覆盖「被审过」的名单、具体评分在中心化 JSON）。结尾提议看某个项目（例如 Safe）的完整评分，或把 CROPS 框架放进账户研究文章，用户没有回复。讲解只在聊天里，没有写成站点文章。
- 2026-11-21 08:49:51，bot 说明 11-19、11-20 因 wrangler 无法写入 root 拥有的 `/node_modules` 而断更，并问要不要改 `publish.sh`，让缓存写到构建目录。21:52:39 用户原话：「修好。」对应提交 `7e8bf62`（2026-11-21 21:53 UTC+7）。现行 `publish.sh` 已改为在 git clone 里工作，仍会在 `site/` 下建本地 `node_modules`（不进 git）。
- 2026-11-21 21:52:08，用户原话：「leanETH,这个概念你能根据我们的知识库给我讲解一下吗？」21:54:25 bot 根据日报知识库讲解了 Lean Ethereum（不是单个 EIP，而是后量子路线）：leanVM、leanSPHINCS、leanXMSS、leanSTARK / leanPCS、Lean Consensus / leanDA，以及与 Frame 交易（EIP-8141）和账户迁移的关系。结尾原话：「想深入哪个部分？我可以专门给 leanVM 聚合，或者 lean transactions 对钱包的影响，写一篇像理想账户那样的长文。」用户没有回复。讲解只在聊天里，没有另存成站点文章。

### 2026-12-04 交接

- 09:34:03，用户原话：「对你把你的记忆转交给这个topic researcharch boat。对，这样的话他能够继续完成你的任务。下你也再核对一遍，我要求完整的交接。」

自 leanETH / 「修好」之后到交接当天，用户在该 bot 聊天里没有再发新的内容偏好，中间各天主要是例行日报送达。
