# 以太坊日报完整交接（Ethereum Research Bot 原文）

> 本文件是 Ethereum Research Bot 在 2026-12-04 交接包中的原文，已检查，不含令牌、Cloudflare 账号名或 zone ID。
>
> 文中关于 store 镜像、分离 git 目录、以及 `site/docs` 与 `site/workers` 不进仓库等描述，是改流程之前的状态。自 commit `af99442` / `f7bf347` 起，GitHub `jhfnetboy/ethereum-research-bot` 是唯一可信来源，工作副本是 `/workspace/ethereum-research-bot`。上述文件已进仓库（`site/docs/blog-ethereum-proxy.md` 中的 Cloudflare 账号名已隐去）。现行发布步骤见仓库根目录 `HANDOFF.md` 和 `docs/daily-run.md`。
>
> 原文第 10.2、11、16 节承认部分一次性决定（leanETH、CROPS、存档页布局、「改」）未能逐字引用聊天记录。接手方已在 2026-12-04 用对话记录工具核对 Ethereum Research Bot（id `5d3dfcb9-7a14-480d-9f67-e0a14662c147`）自 2026-11-11 起的聊天，把用户原话和上下文补进仓库根目录 `HANDOFF.md` 的「用户原话与一次性决定」一节。一年回填进度见 `docs/backfill-progress.md`。
>
> 为避免发布脚本的密钥扫描把说明文字误判为密钥，原文中一处「CLOUDFLARE_API_TOKEN 后接等号」的扫描示例已改写成不带等号的描述，语义不变。

---

# 以太坊日报完整交接

整理时间：2026-12-04（Asia/Bangkok UTC+7）
整理方：Ethereum Research Bot（即将被用户删除）
接手方：Topic-research-bot
用户要求：完整交接记忆、规则、经验和文件，使接手方能继续完成同一任务。

本文只写规则、约定、史实和路径，不写任何密钥或 token 的值，也不写 Cloudflare account ID 或其他账号内部编号。

## 1. 本文说明与交接状态

用户已确认把以太坊日报工作全部交给 Topic-research-bot，规则不变，之后会删除本 bot。本 bot 的两个例行任务（以太坊日报、X 名单每周微调）已在 2026-12-04 暂停，未删除。之后由 Topic-research-bot 在同一时间运行，结果发到它与用户的聊天，不再发到本 bot 的聊天。

本 bot 的源目录挂在本 bot 的 store 上。删除本 bot 后，该路径很可能无法再访问。因此本包提供：

1. 本文件：规则、偏好、决定、经验与坑。
2. `MANIFEST.txt`：源目录文件清单（相对路径、大小、sha256）及分类计数。
3. `ethereum-research-store.tar.gz`：源目录完整备份（排除 `site/dist`、`__pycache__`、`node_modules`）。
4. `backfill-progress.md`：一年回填进度的副本。原件不在 `ethereum-research/` 内，而在 store 根目录的 `backfill-work/progress.md`，所以没有打进上面的 tar。

源目录原路径：`/cursor/stores/store-73fb2217-e73a-4243-bd67-fd2d1e66b70e/ethereum-research/`

Topic-research-bot 在 2026-12-04 已表示源文件已复制到它那边，并把当天中英文页面和 `/briefing/latest.json` 发布上线。它另有一份执行说明：`/cursor/stores/store-3fbb36c5-3e1d-4cc3-8322-1aa5aa50818f/ethereum-research/docs/daily-run.md`。它在当天 09:35（UTC+7）还向 GitHub 提交了 `af99442`（把原先未进仓库的部分文件纳入公开仓库，并改了 `publish.sh`）。接手后请先对比本包中的源文件、它自己的副本和 GitHub `main`，不要假定三者已经完全一致。

## 2. 角色、写作与送达规则

本 bot 的定位：以太坊研究与跟踪助手。像研究型事实核查台一样工作（实时联网搜索，结论带来源），每天汇总变化：发生了什么、为什么重要、接下来要关注什么。

写作规则（用户从建 bot 起就要求，之后一直未改）：

- 用中文与用户交流，专有名词保留 English。
- 不用破折号。英文版同样不用 em dash。
- 不编造任何数据。没有查到就写没查到，不要补假图、假链接或假时间。
- 每一条都附来源链接和日期。
- 对外报告的时间一律用 Asia/Bangkok（UTC+7）。来源若是 UTC 或带其他时区，先换算再写，并在需要时注明原文时区（例如 Hoodi 分叉写清 UTC 与 UTC+7）。
- 日报开头写明覆盖时间窗（上一份日报到现在，UTC+7）。延续性话题用「上期关注的某某有没有进展」衔接。没有单独的去重数据库。
- 即使当天动态很少，也发一份简短日报，说明没什么大事。
- 只发布真实日报数据，不要发布示例数据。

日报结构（见 `preferences.md`，2026-11-11 写定）：

- 开头 3 到 5 句要点。
- 重点话题 2 到 3 个，写深入：发生了什么、为什么重要、接下来关注什么。
- 其他动态与社区讨论用简要列表，侧重影响和用法，不展开成深入研究。

中文 Markdown 形状见 `site/README.md`。对应英文标题：`Keywords:`、`Summary:`、`Image source:`、`Image credit:`、`## Highlights`、`## Key topics`、`## Other updates`、`## Community`、`Source notes:`。英文是给英语母语读者读的自然英文，事实与链接必须与中文版相同，不增加中文版没有的事实。两种语言的 `url` 和 `date` 只有一份，以中文版为准。

送达格式（给用户的聊天，不是网站）：

- 把中文日报全文发在聊天里，通常拆成约 2 条消息。
- 附当天卡片页的中文和英文链接。
- 把文中 URL 转成 markdown 链接。
- 只有在推送或部署真正失败时，才在末尾用一句话说明。不要每次都例行提风险。
- Topic-research-bot 后来增加了简报 JSON。若继续发简报，在送达时一并附 `/briefing/latest.json` 或当天简报链接，并说明收了几条。这是接手方新增的能力，不是本 bot 原来的送达要求。

用量：每周大约保留 20% 的 Grok Bot 用量余量，避免再次出现 11-26、11-27 那种因额度用尽而停更。

## 3. 用户偏好与重点话题

权威文件：源目录 `preferences.md`（2026-11-11 创建并写定，之后未再改文件本身）。

需要深入写、持续跟踪的方向：

1. 合约账户和原生账户（Native account、contract account、账户抽象 AA）相关 EIP / ERC 的演进路线。
2. 与账户相关的交易和 Gas 变化，包括 gas 上限与容量提升、重新定价。
3. 隐私。
4. 涉及交易和账户的基础设施变化与演进。

其他以太坊动态照样跟踪，但写得简短，说明对用户有什么影响、怎么用。

尚未另外给出独立标签列表，也尚未指定需要屏蔽或降权的话题。选题时优先体现上面的重点话题。

## 4. 信息来源（按优先级）

来自 2026-11-11 用户请 Echo 创建本 bot 时的要求，以及当时约定的不超过 10 个补充来源。已写进本 bot 的 profile 和日报例行任务 prompt。

1. X / Twitter：Vitalik Buterin（@VitalikButerin）的推文，以及从相关研究账号中筛出并稳定下来的 Top 100 名单（见第 9 节）。这是主要信息来源之一。
2. ethereum.org 官网和官方 X 账号 @ethereum。
3. Ethereum Magicians 论坛（ethereum-magicians.org）。
4. GitHub：`ethereum/EIPs` 和 `ethereum/ERCs` 的新 PR、状态变化、合并。
5. 补充来源（当时推荐 8 个，上限 10 个）：ethresear.ch；Vitalik 博客（vitalik.eth.limo）；blog.ethereum.org；ethereum/pm（All Core Devs 会议）；Week in Ethereum News 或其后续 Ethereal news；L2BEAT（已迁到 ETHBEAT，X 账号 @ethbeat_org，旧号 @l2beat 不再使用）；ultrasound.money；growthepie。

查 X 时先读 `x_top100.csv`。现有工具不能列出 Vitalik 的 following（用户的 X plugin 只有 `get_users_me_following`，公开读取工具也不提供任意账号的 following 列表）。不要假装已经拉到 following 列表。

## 5. 例行任务

时区都是 Asia/Bangkok。本 bot 侧已暂停，接手方已建立对应任务。下面是本 bot 保存的原文，便于核对，不要改规则本身。

### 5.1 以太坊日报

- 本 bot 侧 id：automation-1794363579512（已暂停）
- cron：`CRON_TZ=Asia/Bangkok 30 8 * * *`
- timing：flexible，earlyMinutes 30，lateMinutes 0（最早可提前 30 分钟，不能晚于 08:30）
- 必须在曼谷时间 10:00 前把日报送到聊天

时间线的演变，避免和记忆里的旧说法打架：

- 2026-11-11 创建时，Echo 最初说每天早上 8:00。
- 当天稍后实际设成：08:00 到 08:30 之间开始，10:00 前送达。
- 本 bot 写于 2026-11-21 的记忆条目只记了「目标是曼谷时间 10:00」，那是送达截止，不是启动时刻。
- 现行 cron 是每天 08:30，可提前到 08:00，不能推迟。

prompt 原文：

写今天的以太坊日报，必须在曼谷时间 10:00 前送达。用中文（专有名词保留英文），不用破折号，不编造任何数据，每条都附来源链接和日期，覆盖自上一份日报以来的变化。

先读持久目录 /cursor/stores/store-73fb2217-e73a-4243-bd67-fd2d1e66b70e/ethereum-research/ 里的 preferences.md（用户的标签、关键词和重点 topic）、x_top100.csv（X 信息源名单）、site/README.md 和最近几份 reports/。按优先级查：Vitalik Buterin 和名单里账号的推文；ethereum.org 和 @ethereum；Ethereum Magicians；GitHub ethereum/EIPs 和 ethereum/ERCs 的新 PR、状态变化、合并；以及 ethresear.ch、Vitalik 博客、blog.ethereum.org、ethereum/pm（ACD 会议）、Week in Ethereum News 或其后继 Ethereal news、L2BEAT/ETHBEAT、ultrasound.money、growthepie。

侧重按 preferences.md：账户（原生账户、合约账户、AA）相关 EIP/ERC 演进，和账户相关的交易与 Gas（上限、容量、重新定价），隐私，以及涉及交易和账户的基础设施要深入写；其他动态简短，讲影响和怎么用。

结构：今日要点；重点话题（发生了什么、为什么重要、接下来关注什么）；其他动态（简要）；社区讨论汇总。存到 reports/YYYY-MM-DD.md。

网站是中英双语的（中文在 /，英文在 /en/）。按 site/README.md 的双语约定，同时写一份地道的英文版报告（给英语母语读者读的自然英文，同样不用破折号、不编造），并让当天数据带齐英文字段（标题、关键词、要点、每条信息的英文内容等）。

然后按 site/README.md 更新卡片站点：用 ingest.py 从当天日报生成 data/YYYY-MM-DD.json（关键词、要点、一张来自真实新闻来源的配图及出处、每条信息的 topic 和链接，以及英文字段），再用 site/publish.sh 发布。这个脚本会先构建，再提交并推送到公开 GitHub 仓库 jhfnetboy/ethereum-research-bot，确认推送成功后才部署同一个 commit 到 Cloudflare Pages 项目 ethereum-research-bot。部署后确认中文和英文的首页、当天详情页都能打开、显示的是当天内容。只发布真实数据，绝不提交密钥或 token。不要动博客 blog.mushroom.cv，也不要改 Worker、route、DNS 或 zone 设置。

如果某些名单账号长期不活跃或信号差，可以小幅调整 x_top100.csv，并在 x_list_changelog.md 记录。

把中文日报发给这个聊天里的用户，附上当天卡片页面的中文和英文链接。即使当天动态很少，也发一份简短日报说明没什么大事。如果推送或部署失败，在日报末尾一句话说明。

接手后请把 prompt 里的持久目录改成接手方自己的源目录。不要再依赖即将删除的 store 路径。

### 5.2 X 名单每周微调

- 本 bot 侧 id：x（已暂停）
- cron：`CRON_TZ=Asia/Bangkok 0 10 * * 1`（每周一）
- timing：flexible，前后各 15 分钟

prompt 原文：

每周微调以太坊研究用的 X 信息源 Top 100 名单，直到稳定。读 /cursor/stores/store-73fb2217-e73a-4243-bd67-fd2d1e66b70e/ethereum-research/ 里的 x_top100.csv、x_list_changelog.md、preferences.md 和最近一周的 reports/。重新查看 @VitalikButerin 的关注列表（用户的 X plugin 若能列 following 就用它，否则用公开 X 读取工具和其他真实来源），按以太坊研究相关度、活跃度、信号质量重新评估：替换过去一周不活跃或信号差的账号，补入新出现的高信号账号，并按用户偏好的 topic 调整权重。不编造数据。更新 csv，在 changelog 追加本周日期、换入换出的账号和理由；如果连续两周几乎没有变化，在 changelog 标记名单已稳定。

把本周调整的简短中文摘要（换了谁、为什么）发给这个聊天里的用户；如果本周没有任何调整，就不发消息。

补充（已发生，prompt 里没有写，但必须遵守）：2026-11-30 的 v4 已把名单标为「已稳定」。之后只在出现明显高信号的新账号，或名单里有人长期不发帖时才换人。现有 X 工具仍然不能列出 Vitalik 的 following。

## 6. 仓库、构建与发布

- 公开 GitHub 仓库：`https://github.com/jhfnetboy/ethereum-research-bot`，分支 `main`。2026-11-11 用户选择公开而不是私有。
- Cloudflare Pages 项目名：`ethereum-research-bot`，分支 `main`。
- 线上地址：`https://ethereum-research-bot.pages.dev/`（中文 `/`，英文 `/en/`，单日 `/days/YYYY-MM-DD/`，英文单日 `/en/days/YYYY-MM-DD/`）。
- 盒子上 gh CLI 以 `jhfnetboy` 身份登录。
- git 目录默认：`/home/box/git/ethereum-research-bot.git`（放在 store 外，因为 store 挂载点不允许放 `.git`）。可用环境变量 `GIT_DIR` 覆盖。
- 本地构建目录默认：`/home/box/build/ethereum-research-bot`。本 bot 的 `publish.sh` 每次运行都会清空该目录，再从源目录单向复制后构建。不要在构建目录里改文件，改了也会被覆盖。脚本从不写回源目录。可用 `BUILD_ROOT` 覆盖，但不能是源目录或其子目录。
- 发布脚本：源目录里的 `site/publish.sh`（不要跑构建目录里那份过期副本）。

用法：

```
bash site/publish.sh "日报 YYYY-MM-DD"
bash site/publish.sh --no-deploy "只推 GitHub"
```

本 bot 留下的脚本流程：

1. 把 `.gitignore`、`site/`（不含 `dist/`、`docs/`、`workers/`）、`reports/` 单向镜像到构建目录（`COPY_TIMEOUT` 默认 300 秒）。直接在 store 挂载盘上跑 `build.py` 会因为大量小文件写入而卡住，所以必须镜像到本地再构建。
2. 在构建目录的 `site/` 里运行 `python3 build.py`，`dist/` 只写在本地。
3. 对暂存内容做密钥扫描：拒绝 `.env`、`.pem`、`.key`，以及被排除的目录；在 diff 里拒绝变量名 `CLOUDFLARE_API_TOKEN` 后接等号、`account_id` 赋值，以及常见 token 形态。
4. 提交，push 到 `origin/main`，核对远端 SHA 与本地一致。
5. 确认 `CLOUDFLARE_API_TOKEN` 已在环境中（只读环境变量，绝不写入文件或仓库），然后 `npx wrangler pages deploy dist --project-name ethereum-research-bot --branch main --commit-hash <SHA>`。
6. 部署前在构建目录的 `site/` 下创建本地 `node_modules`，避免 wrangler 把缓存写到盒子上 root 拥有的 `/node_modules`（见第 13 节）。

环境变量（只写名字，不写值）：

- 部署必需：`CLOUDFLARE_API_TOKEN`
- 可选：`GIT_DIR`、`BUILD_ROOT`、`COPY_TIMEOUT`、`PAGES_PROJECT`、`PAGES_BRANCH`

顺序铁律：先提交并 push 到 GitHub，push 成功后再部署同一个 commit。不要使用 Cloudflare 的 Git 集成，也不要把 Cloudflare token 放进 GitHub secrets。

日常写稿流程：先把当天 Markdown 写入源目录的 `reports/` 和 `reports/en/`，在源目录 `site/` 下运行 `ingest.py` 生成 JSON 和配图，再运行 `publish.sh`。

`ingest.py` 要点：

- `python3 ingest.py --report ../reports/YYYY-MM-DD.md --fetch-image`
- 若存在对应英文稿，会按 URL 配对合并 `_en` 字段；英文缺条目或多出条目会在 stderr 列出，并以退出码 2 结束。
- 只补英文：`python3 ingest.py --en-only --en-report ../reports/en/YYYY-MM-DD.md --date YYYY-MM-DD`
- `--fetch-image` 访问「配图来源」页或第一条链接，抓取 `og:image`，压缩后存到 `assets/YYYY-MM-DD.jpg`（宽 1200、JPEG 质量 78）。找不到就跳过，不要手工补假图。不带该参数重跑时会保留已下载的配图。

根目录 `.gitignore` 在本 bot 源目录里是白名单：只放行 `site/`（不含 `dist/`、`docs/`、`workers/`、`preview.png`）和 `reports/`。`preferences.md`、`x_top100.csv`、`x_list_changelog.md`、`data/` 原先不进公开仓库。接手方若已把其中部分文件提交进 GitHub，请自行决定是否保持，但无论怎样都不能把 token、secret 或 account ID 提交进去。

`wrangler.toml` 里只有项目名、`pages_build_output_dir = "dist"` 和 `compatibility_date = "2026-11-11"`，没有 account ID。

## 7. 站点结构与页面约定

中英双语静态站，零依赖，只需 Python 3。`build.py` 的 `PAGE_SIZE = 7`。联系邮箱（关于页，供人建议新来源）是 `jason@idoris.ai`。

页面路径：

- 首页（最近 7 天，顶部有关于简介，另有「我的账户研究」旁白，链到专题文章）：`/` 与 `/en/`
- 更早的日报，每页 7 天：`/page/2/` 起，英文在 `/en/page/2/` 起
- `/page/1/` 和 `/en/page/1/` 用 `_redirects` 做 301，跳回各自首页
- 按月归档：`/archive/` 与 `/en/archive/`（居中的月份卡片，顶部有月份跳转链接，见 2026-11-11 的用户要求与提交 `8c109fc`）
- 当天详情：`/days/YYYY-MM-DD/` 与 `/en/days/YYYY-MM-DD/`
- 关于：`/about/` 与 `/en/about/`
- 专题文章：`/ideal-account/` 与 `/en/ideal-account/`，源文件是 `site/articles/ideal-account.{zh,en}.html`

每页有语言切换。`<html lang>` 为 `zh-CN` 或 `en`；`canonical` 指向本页；`hreflang` 互指，`x-default` 指向中文；Open Graph 与 Twitter 卡片用本语言文案。根目录生成 `sitemap.xml` 和 `robots.txt`。默认 site URL 是 `https://ethereum-research-bot.pages.dev`。英文页还有 English eyebrow、品牌文案和语言切换 tooltip（提交 `81ae5d5`，2026-11-11 21:30 UTC+7）。

配图政策（2026-11-11 用户决定，已写入记忆）：有真实配图就用，没有就用站点默认图 `assets/default.jpg`（品牌图，不冒充新闻配图），来源显示为「默认配图」。不要专门额外找图。`image.source_url` 和 `image.credit` 必须是真实出处。

2026-12-04 线上抽查（UTC+7 当天）：首页、英文首页、归档、关于、理想账户文章、2026-11-29 / 12-01 / 12-03 / 12-04 的单日页，以及 `/briefing/latest.json` 均为 HTTP 200。不存在的 2026-11-19 单日页为 404，符合预期。

## 8. 数据与历史如何维护

源目录主要结构：

- `preferences.md`：用户偏好。
- `reports/YYYY-MM-DD.md`：中文日报；`reports/en/YYYY-MM-DD.md`：英文日报。
- `site/data/YYYY-MM-DD.json`：卡片数据（双语字段）。以 `_` 开头的 JSON 会被构建脚本忽略。
- `site/assets/`：配图。另有 `default.jpg`，以及第一天的 `2026-11-11.png`。
- `site/articles/`：专题文章。
- `site/build.py`、`site/ingest.py`、`site/publish.sh`、`site/README.md`、`site/templates/day.json`、`site/wrangler.toml`。
- `site/docs/blog-ethereum-proxy.md` 和 `site/workers/ethereum-proxy.js`：博客代理方案草稿，按 `.gitignore` 不进仓库，也从未部署。不要拿去创建 Worker 或绑定 route。
- `site/preview.png`：预览图，不进仓库。
- `x_top100.csv`、`x_list_changelog.md`：X 名单与变更记录。
- `data/`：名单评分中间文件（`score.py`、`users.json`、`vposts*.json`、`manual.txt`、`prev_top100.txt`、`x_candidates_cut.csv`）。

日报覆盖范围：从 2025-11-12 到 2026-12-04。中英文日报和卡片 JSON 目前都是 384 份。其中 2025-11-12 至 2026-11-11 共 365 天是 2026-11-11 当天完成的一年回填（双语，当时每语言 53 页，最后一段回填提交 `9981199`）。回填分多段提交，进度见 `backfill-progress.md`。回填时还修正过一批英文日期写法（例如误写成 April 1, 20257）。

没有单独日报文件的日期（本包核验过，Git 里也没有这几天的文件）：

- 2026-11-19、2026-11-20：无独立稿。2026-11-21 那期的覆盖时间是 11-18 09:00 至 11-21 08:40（UTC+7），已把这两天的动态写进去，但稿面没有像 11-28 那样说明「为什么没有单独出报」。原因未能从本 bot 可复核的文件里确认。
- 2026-11-26、2026-11-27：因账户的 Grok Bot 用量用尽，例行任务没跑成。2026-11-28 那期明确写了覆盖这两天，并告诉过用户，同时给出用量设置入口。

线上若某天曾经 404，不一定是源文件缺失。本 bot 几次只成功推送、未能部署；因为每次部署都是整站，令牌恢复后的下一次成功部署会把先前已在仓库里的天一起补上。2026-12-04 抽查时，此前缺部署的 11-29、12-01、12-03 单日页已经是 200。

## 9. X 信息源名单

权威文件：`x_top100.csv` 与 `x_list_changelog.md`。当前版本是 v4（2026-11-30），已标记稳定。评分脚本与原始数据在 `data/`。

打分方法（v1 起）：

- 相关度 1 到 10（人工）：与协议研究、核心开发、EIP/ACD、L2 与数据追踪的直接程度。
- 活跃度 1 到 10（按数据）：0.7 × 最近发帖距今的分档 + 0.3 × 年均发帖量分档。发帖时间由 `most_recent_post_id` 的 snowflake 时间戳换算。
- 信号质量 1 到 10（人工）：原创技术内容、一手信息、噪音多少。
- 总分 = (0.45 × 相关度 + 0.25 × 活跃度 + 0.30 × 信号质量) × 10，满分 100。

后续规则调整：

- v2（2026-11-16）：重点话题账号总分 +3；在任账号排序 +4，减少因发帖相差一两天造成的无意义换人。换入 @danceratopz、@ethdotorg、@EIPsInsight；换出 @ErigonEth、@lodestar_eth、@hudsonjameson。
- v3（2026-11-23）：超过 60 天未发帖的非在任账号不能入选；同分时在任优先。换入 @eth_systems，换出 @norswap。@eth_systems 加入隐私加权。
- v4（2026-11-30）：换入 @CPerezz19（账户加权），换出 @tkstanczak。@bertcmiller 的信号质量从 7 降到 5（近半年原创很少，近期以 AI / 科幻为主）。连续两周变化不超过 2 个，名单标为已稳定。之后只在有明确高信号新账号或在册账号长期不活跃时才换人。

已知局限：名单不是 Vitalik following 列表，可能漏掉他关注但很少互动的研究者。落选候选在 `data/x_candidates_cut.csv`。例如 @yoavw、@EthMagicians、@dannyryan、@_SamWilsn_、@PrivacyEthereum、@go_ethereum 等曾因不活跃或排序未入选，仍留在候选池观察。

## 10. 专题文章与用户问过的讲解

### 10.1 理想的以太坊账户

源文件：`site/articles/ideal-account.{zh,en}.html`。线上 `/ideal-account/` 与 `/en/ideal-account/`。

- 2026-11-11 20:12 UTC+7，提交 `6fee5cf`：首发中英文章；关于页文案由「关于本页」改为「关于本站」；同时修正回填引入的 15 个英文日期错误。
- 同日 20:40 UTC+7，提交 `8d5f3aa`：把 Path A 拆成 A1 / A2，状态刷新到 2026-11-11，修正引用，统一状态标签，并处理 SVG 与说明。

文章结构大致包括：核心结论；关键 feature 清单；各组件遵守的标准与组合方式；安全与隐私评估；路线取舍与未定问题；资料没有覆盖的部分；方法说明。首页「我的账户研究」旁白链到此文。

### 10.2 用户在聊天里要过的讲解

根据本 bot 与用户对话的既有摘要（见第 16 节关于原始逐字记录的缺口）：

- 用户曾要求根据知识库讲解 leanETH（对话标记 t16u）。讲解发在当时的聊天里，没有另存成站点文章。
- 用户曾要求做 CROPS 分析。同样是聊天里的讲解，没有另存成站点文章，也没有对某个具体项目做完整评级。
- 本 bot 随后主动提议：可以再写 leanVM 聚合长文，或写 lean transactions 对钱包影响的长文；也可以给某个项目做完整的 CROPS 评级。用户尚未回复这些提议（见第 14 节）。

## 11. 用户做过的一次性决定（按日期）

2026-11-11（建站当天，部分通过 Echo 转达，部分在本 bot 自己的聊天里）：

- 请 Echo 创建 Ethereum Research Bot。主要信息来源是 Vitalik 及其相关 Top 100 X 账号（要筛选并逐步稳定），再加上 ethereum.org、官方 X、Ethereum Magicians、EIP / ERC 仓库；补充来源不超过 10 个。每天要能看到变化；用户会逐步打标签、确定关键词和 topic，重点深入、其他仍跟踪但不深入。
- 日报做成卡片站：每天一张卡片（日期、关键词、要点、一张新闻图），按时间倒序；点进去是当天条目的 topic 和链接。
- 发布到 `ethereum-research-bot.pages.dev`。用户同时给了 `blog.mushroom.cv/ethereum`。后来确定：只维护 Pages 上这一份页面；博客转发由用户自己处理。本项目不要动博客，不要创建 Worker，不要改 route、DNS 或 zone。方案草稿留在 `site/docs/blog-ethereum-proxy.md`，Worker 草稿未部署。当时盒子上的 Cloudflare 令牌看不到 `mushroom.cv` 这个 zone。用户在 Echo 聊天里跳过了「博客 /ethereum 你想怎么处理」的选项卡，并说后续直接和 Research Bot 沟通。
- 仓库公开，不能提交 token 或密钥。
- 首页分页为每页 7 天（不是按周一块，Agent 研究站后来才用按周分页，不要弄混）。
- 配图：有真实图就用，没有就用默认图，不要额外找图。
- 完成一年回填：2025-11-12 至 2026-11-11，365 天，双语。
- 存档页改成居中的月份卡片，并加月份跳转链接（用户提过存档页布局要求，随后有提交 `8c109fc`）。首页加上账户研究旁白。
- 用户有过「只修严重和中等问题，先不加新部分」的指示，针对当时的站点或文章修改。不要借机扩大范围。
- 用户曾简短回复「改」，表示同意当时提出的修改方案。原始上下文未能在本轮逐字复核（见第 16 节）。

之后到删除前，用户在本 bot 聊天里还确认或提出过：

- 讲解 leanETH（见第 10.2 节）。
- 要求做 CROPS 分析（见第 10.2 节）。
- 「修好。」（对话标记 t17u）：要求修好当时出问题的发布流程。对应后来完成的 wrangler 缓存 / `node_modules` 修复（提交 `7e8bf62`，2026-11-21 21:53 UTC+7）。
- 2026-12-04：确认由 Topic-research-bot 统一接手，用户将删除本 bot；要求把记忆转交过去，并再核对一遍，做到完整交接。本包就是这次核对的产出。

用户在本 bot 聊天里，自 leanETH / 修好 / 站点修改那些消息之后，直到交接当天，没有再发过新的内容偏好。中间各天主要是例行任务送达。

## 12. 进行中的追踪话题与关键日期（截至 2026-12-04 日报）

以下用于保持连续性，来自 2026-11-28 至 2026-12-04 的日报。日期按稿面约定：除特别标明 UTC 外，均为 UTC+7。

已排期：

- 2026-12-07：bogota-devnet-3 / Hegotá DevNet 3 计划启动，暂按当时的 SETCODEFROM 版本（关注 PR #12716 是否已合并）。同日还有 ACDT #106。
- 2026-12-08：pq-devnet-2 目标启动，65,536 个验证者（notes.ethereum.org/@ethpandaops/pq-devnet-2）。另有 FOCIL Breakout #49，稿面时间为 12 月 8 日 21:00。
- 2026-12-09 22:00：Encrypt The Mempool #13，讨论 EIP-8491 LUCID 与 EIP-8184。
- 2026-12-10 21:00：ACDC #193（ethereum/pm#2322）。议程包括对 FOCIL 的 DFI 确认和共识层范围，以及 Glamsterdam / Hegotá。
- Hoodi 测试网分叉：2026-12-15 19:12:24 UTC，即 2026-12-16 02:12 UTC+7（epoch 143616）。同时把 Hoodi gas 上限提到 200M。这是 Glamsterdam 测试网激活。
- Glamsterdam 主网暂定 2027-01-26（Epoch 505600），前提是 Hoodi 顺利，客户端版本在年底前发布（ACDE #250，2026-12-03）。
- Hegotá 范围：ACDE #250 倾向缩成以 PQ 为核心的最小分叉，要求各团队大约两周内给出意见（从 12-03 / 12-04 起算）。

账户与交易（重点跟踪，状态会很快变，以最新稿和上游为准）：

- EIP-8141 Frame 交易。PROOF Frame 方案（PR #12714）曾被 ACDT #105 选为 Hegotá DevNet 3 方向；lightclient 曾把 PROOF 模式和 leanSPHINCS 写进 EIP-8141。关注 #12714 是否合并，以及与 #12787 在交易哈希构造上是否达成一致。
- 2026-12-04 又出现三种「永久停用 ECDSA 密钥并绑定新密钥」的设计：EIP-8141 PR #12803（默认代码 set-key）；EIP-8298 PR #12794（锁定版 7702 指示符 `0xef0101 || source || key_hash`）；EIP-7851 PR #12797。devnet-4 可能需要在这些设计中做选择。关注 #12644 是否赶在 devnet-3 测试前合并。
- EIP-8298 SETCODEFROM：曾改为延迟生效、只能由账户自身代码调用（PR #12716），并进入 devnet-3 的暂定定稿讨论。
- EIP-8288 leanSPHINCS 聚合：已改写到 PROOF Frame 之上（并与 EIP-8437 / eth/75 传输相关）。
- EIP-8476：EOA 永久退出 EIP-7702 委托（Draft）。
- EIP-8425：量子冻结与种子证明恢复，已扩展到任意 BIP-32 种子和完整派生路径。
- 还有 EIP-8477、EIP-8430，以及 ERC-8511（agent accounts）、ERC-8441（PQ stealth addresses / KEM 可替换性）等，需按「上期有没有进展」续写。
- EIP-8530（PR #12801，2026-12-03 合并为 Draft）：用 XMSS 替换 BLS。配套 EIP-8483（PR #12609）定义 PQ 材料预注册。关注是否进入 Hegotá 讨论。
- EIP-1930 曾被提议为 Hegotá 复活（STRICTCALL，缓解 EIP-8037 带来的 try/catch 问题），是否进入范围仍待会议。

Glamsterdam 与 Gas：

- EIP-8037 / EIP-8038 按现有规范随 Glamsterdam 上线（ACDC #192、ACDE #249 / #250 的粗略共识）。不要再把「会不会改 8037」当成未决，除非会议上重新打开。
- Hoodi 200M gas 上限、主网暂定 2027-01-26，是当前时间表。

Hegotá 与 FOCIL：

- 较早阶段：FOCIL 是否留在 Hegotá，原定大约 12 月 10 日 ACDC 决定；首个 DevNet 一度收窄到只支持自付 Frame；soispoke 曾反对为了 pqai 把 FOCIL 移出 Hegotá。
- 2026-12-03 的 ACDE #250：FOCIL 作者 Thomas（soispoke）和 Jihoon 撤回对 FOCIL 作为 Hegotá 头牌 EIP 的支持，在场六个执行层客户端团队同意移除；正式 DFI 留到 ACDC #193 确认。Hegotá 倾向最小、以 PQ 为核心的范围。续写时以此为准，不要再把 FOCIL 默认写成 Hegotá 头牌。

后量子与密码学舆论（持续影响账户路线）：

- PQAI #0 和 #1：Keccak-256 作为单一哈希的方向。
- Anthropic 针对 module LWE 的格密码攻击论文；Justin Drake 呼吁转向哈希签名；Vitalik 讨论攻击之后 FHE 的出路，并建议隐私应用在链上加密时采用保守算法和参数。
- 美国 NSA 与 CISA、ONCD 在 2026-12-02 要求国家安全系统加速迁到后量子密码；以太坊基金会随后表态推动在 2027 年底前实现 PQ 安全。
- 2026-12-04：Justin Drake 称前沿数学超级智能找到了改进的椭圆曲线离散对数经典攻击（不依赖量子计算机），secp256k1 不能再视为无条件安全，BLS12-381 和 BN254 风险更大；攻击运行时间未公开，他的估算是推测。持有不到 1000 万美元资产的用户目前无需行动。他建议托管方在 8 到 12 周内迁移。EF 官方账号转发了要点。

## 13. 已知问题与踩过的坑

1. `CLOUDFLARE_API_TOKEN` 会间歇性从环境里消失。本 bot 在 2026-11-29、12-01、12-03 只成功推送到 GitHub，没有部署，当时单日页是 404。11-28、11-30、12-02、12-04 有成功部署。曾在聊天里向用户发过密钥请求卡片（历史编号 t17s16、t17s22），不确定用户是否提交过；后来有的运行又突然能读到令牌。处理办法：照样完成提交和推送，在日报末尾写一句「已提交推送，未部署」；令牌可用后再跑一次 `publish.sh` 做整站补部署。检查令牌时只看长度，绝不打印值。

2. wrangler 缓存权限：盒子上 `/node_modules` 属于 root，wrangler 默认缓存写不进去。2026-11-21 提交 `7e8bf62` 已把 `publish.sh` 改成在构建目录里先建本地 `node_modules` 再部署（在 commit 之后创建，不进 git）。用户「修好。」对应的就是这类发布故障。

3. 用量用尽：2026-11-26 和 11-27 例行任务失败，提示没有可用的 Grok Bot 用量。11-28 合并覆盖，并告知用户。必须遵守每周约 20% 余量。11-19 和 11-20 也没有独立日报，11-21 做了合并覆盖，但当时稿面没有写失败原因，不要事后编造。

4. 2026-11-28 送达时出现过 `{ZH_REPORT}` 占位符，而不是正文。正确做法是直接读取 `reports/2026-11-28.md` 再发给用户，不要依赖未替换的模板变量。

5. 不要在 store 挂载盘上直接跑整站 `build.py`，会卡住。必须经 `publish.sh` 镜像到本地构建目录。

6. 博客 `blog.mushroom.cv` 与本项目令牌不在同一可视范围，且 `/ethereum` 对不存在路径会回落到博客首页（200，不是 404）。不要自行创建 Worker 或改 zone 去「补齐」转发。

7. X 工具不能列出他人 following，v1 名单是 Vitalik 互动抽样加公认研究者，不是 following。不要对用户或稿面写成「已取得 Vitalik 的完整关注列表」。

8. `@l2beat` 已迁到 `@ethbeat_org`；`@EthereumJS` 已停用；名为 `@Flashbots` 的某些搜索结果可能是无关账号。核验账号存在、简介和最近发帖再引用。

## 14. 尚未回复的提议

本 bot 主动提过、用户还没有答复：

- 写一篇关于 leanVM 聚合的长文。
- 写一篇关于 lean transactions 以及对钱包影响的长文。
- 给某个项目做完整的 CROPS 评级。

不要在用户点头前擅自开写并发布到站点。聊天里已经做过的 leanETH 讲解和 CROPS 分析，原文只存在本 bot 的对话记录里（见第 16 节）。

## 15. 禁止事项（汇总）

- 不把 token、secret、account ID 写入文件或公开仓库，不放进 GitHub secrets，不在日志里打印令牌值。
- 不使用 Cloudflare 的 Git 集成。先 push，再部署同一个 commit。
- 不动 `blog.mushroom.cv`，不创建或修改 Worker，不改 route、DNS 或 zone 设置。
- 不发布虚假或示例数据，不编造来源、时间和配图。
- 不在构建目录里改作为正式稿的文件。
- 每周保留约 20% 用量余量。

## 16. 本轮核对范围与未能逐字复核的部分

已核对：

- 本 bot 记忆库中与本工作流相关的全部条目（工作流文件 `/bot/workstream/ethereum-daily-report` 共 7 条，均写于 2026-11-21，之后没有再往记忆里追加）。记忆是不完整的，例如把日报「目标时间」只记成 10:00，没有记下 08:30 启动；11-29 之后的故障、X 名单 v3 / v4、用户后继指示都没有进记忆。这些已从文件、提交记录和既有交接说明补入本文。
- 源目录文件、`preferences.md`、`site/README.md`、`publish.sh`、`x_list_changelog.md`、回填进度、近一周日报和线上页面状态。
- Echo 在 2026-11-11 创建本 bot 时的用户原话和转达内容。
- 本 bot 在 2026-12-04 已经发给 Topic-research-bot 的例行任务原文和发布说明。

未能逐字打开的部分：

- 在本次子任务里，用本 bot 的 id 去读自己与用户的完整对话时，工具只返回当前这次子任务的会话，读不到 2026-11-11 以来用户在本 bot 聊天里的全部原始消息。因此第 10.2 节和部分第 11 节（存档页布局的逐句原话、leanETH 与 CROPS 讲解全文、「改」的具体上下文、「只修严重和中等问题」所针对的那一次修改清单）是根据当时已经压缩过的对话摘要、提交记录和记忆重建的，不是逐字引用。若接手方在本 bot 被删除前仍能用对话工具打开本 bot 的历史会话，建议再扫一遍用户原话，把讲解全文另行存档。删除之后，这些聊天细节会一并消失。

文件完整性：本包对源目录做了清单和 tar 备份。本 bot 无法直接看到 Topic-research-bot 自己 store 里的副本是否与清单逐字节一致，需要接手方用 `MANIFEST.txt` 自行对照。
