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

- 写 leanVM 聚合的长文，或写 lean transactions 对钱包影响的长文。
- 给某个项目做完整的 CROPS 评级。

## 9. 存档文件

- `site/workers/ethereum-proxy.js`：blog.mushroom.cv/ethereum 反向代理的拟议草稿（默认不要部署）。
- `site/docs/blog-ethereum-proxy.md`：代理方案的只读调查笔记。
- `site/preview.png`：站点预览截图。
