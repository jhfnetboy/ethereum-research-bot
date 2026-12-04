# 以太坊日报：每日执行流程（Topic-research-bot 接手版）

接手说明：本流程原由 Ethereum Research Bot 执行，自 2026-12-04 起由 Topic-research-bot 接手，规则不变。
结果发到 Topic-research-bot 自己的聊天里给用户，不再发到 Ethereum Research Bot 的聊天。
交接说明见根目录 [HANDOFF.md](../HANDOFF.md)。

## 时间

- 例行任务：每天曼谷时间 08:30（北京时间 09:30）。
- 日报日期用曼谷日期。简报 JSON 的 `date` 用北京日期（两者只在曼谷 23:00 到 24:00 之间不同，早上运行时相同）。

## 目录

**GitHub `jhfnetboy/ethereum-research-bot`（公开，main）是唯一可信来源。** 所有相关文件都已提交进仓库，不依赖任何 store 路径。

| 用途 | 路径 |
|---|---|
| 工作副本（普通 git clone） | `/workspace/ethereum-research-bot` |
| GitHub | `jhfnetboy/ethereum-research-bot` |
| Pages | `ethereum-research-bot`，https://ethereum-research-bot.pages.dev/ （中文 /，英文 /en/，单日 /days/YYYY-MM-DD/） |
| 简报 JSON | `/briefing/YYYY-MM-DD.json`、`/briefing/latest.json` |

仓库内容：`reports/`（中文日报）、`reports/en/`（英文日报）、`site/`（build.py、ingest.py、publish.sh、validate_briefing.py、emit_briefing.py、data/ 卡片 JSON、assets/ 配图、articles/ 长文）、`briefing/`（简报 JSON 源文件）、`docs/`（本文）、`HANDOFF.md`（交接说明）、`preferences.md`、`x_top100.csv`、`x_list_changelog.md`、`data/`（X 名单评分中间文件）、`site/workers/` 与 `site/docs/`（blog.mushroom.cv/ethereum 代理的拟议草稿和调查笔记，只存档，不部署）。
`.gitignore` 只忽略构建产物（`site/dist/`）、缓存（`__pycache__/`、`node_modules/`、`.wrangler/`）和密钥文件。

已停用：旧的分离 git 目录 `/home/box/git/ethereum-research-bot.git` 加构建目录 `/home/box/build/ethereum-research-bot` 的镜像流程，以及各 bot 的 store 副本。不要再用它们发布。

## 每日步骤

1. **同步**：`cd /workspace/ethereum-research-bot && git pull --rebase origin main`（工作副本丢失就 `git clone https://github.com/jhfnetboy/ethereum-research-bot.git /workspace/ethereum-research-bot`）。
2. **读偏好与近期日报**：读 `preferences.md` 和最近几份 `reports/`，覆盖“上一份日报到现在”的时间窗，日报开头写明覆盖时间窗（UTC+7）。延续性话题用“上期关注的某某有没有进展”衔接。
3. **收集**：按来源收集以太坊动态。重点话题（深入写）：账户（原生账户、合约账户、AA）、交易和 Gas、隐私、相关基础设施。其他动态写简短，侧重影响和用法。X 读额度与其他 bot 共享，省着用。
4. **写日报**：中文 `reports/YYYY-MM-DD.md`，英文 `reports/en/YYYY-MM-DD.md`。中文为主，专有名词保留英文，不用破折号，不编造，每条附链接和日期，时间用 UTC+7。开头 3 到 5 句要点，重点话题 2 到 3 个。
5. **生成卡片数据**：在仓库 `site/` 下运行 `python3 ingest.py --report ../reports/YYYY-MM-DD.md`（英文：`python3 ingest.py --en-only --en-report ../reports/en/YYYY-MM-DD.md --date YYYY-MM-DD`）。配图有真实来源就用，没有就用默认图，不要专门去找。
6. **写简报 JSON**（Sin90 规范第 4 节，domain=`ethereum`）：
   - 从当天日报里挑条目，写入 `briefing/YYYY-MM-DD.json`，格式：
     `{"date":"YYYY-MM-DD","domain":"ethereum","items":[...]}`
   - 每条字段：`title`（≤20 字）、`one_liner`（≤50 字）、`detail`（2 到 3 句，≤150 字）、`source_url`（https 原文）、`published_at`（ISO 8601 带时区）、`tags`（1 到 3 个，只能取 eip / client-release / ethresear-ch / acd / layer2 / account-abstraction）、`confidence`（verified=读过原文，reported=只看到转述）。
   - 范围：EIP 进展、客户端发布、ethresear.ch 研究帖、ACD 会议结论。不收价格、行情、交易所新闻。
   - 只用一手来源；媒体转载只能找线索，链接给原始出处。最多 6 条，宁缺毋滥，没有就 `items: []`，文件照样发布。同一件事只收一条；过去 7 天已收过、没有新进展的不收。
   - 时间戳来源：GitHub 用 `gh api`（UTC）；Discourse（Magicians、ethresear.ch）用 `.json` 接口的 `created_at`；X 帖可由 status id 换算；只给日期的官方页面写当天 `T00:00:00+08:00`，不要编造具体时刻。
   - 校验：`python3 site/validate_briefing.py briefing`，必须通过。
7. **发布**：
   ```bash
   echo "CF token length: ${#CLOUDFLARE_API_TOKEN}"   # 只看长度，绝不打印令牌
   bash site/publish.sh "日报 YYYY-MM-DD"
   ```
   publish.sh 在 git clone 里依次：`git pull --rebase origin main`，构建（含 dist/briefing/ 与 `_headers` CORS），密钥扫描，commit，push，核对远端 SHA，然后部署同一个 commit 到 Pages。
8. **令牌缺失时**：`CLOUDFLARE_API_TOKEN` 偶发不注入。publish.sh 会在推送成功后报“pushed but not deployed”并以 3 退出。这时照样完成提交和推送，在日报末尾写一句“已提交推送，未部署”。令牌可用后再运行一次 `bash site/publish.sh "补部署 YYYY-MM-DD"` 即可补部署（整站部署，会把之前漏的天一起补上）。
9. **上线检查**：
   ```bash
   for u in / /en/ /days/YYYY-MM-DD/ /en/days/YYYY-MM-DD/; do curl -s -o /dev/null -w "$u %{http_code}\n" "https://ethereum-research-bot.pages.dev$u"; done
   curl -s -D - -o /tmp/b.json https://ethereum-research-bot.pages.dev/briefing/latest.json | grep -iE '^HTTP|content-type|access-control-allow-origin'
   python3 -m json.tool /tmp/b.json | head -5
   ```
10. **送达**：把中文日报全文发到 Topic-research-bot 的聊天里给用户，长的拆成 2 条；附中英文卡片链接和简报 JSON 链接，并列出简报收了几条。即使当天动态很少，也发一份简短日报说明没什么大事。推送或部署失败时在末尾一句话说明。

## 每周一：X 名单微调（曼谷时间 10:00）

读仓库里的 `x_top100.csv`、`x_list_changelog.md`、`preferences.md` 和最近一周 `reports/`。重新评估以太坊研究相关度、活跃度、信号质量：替换过去一周不活跃或信号差的账号，补入新出现的高信号账号。不编造数据。更新 csv，在 changelog 追加本周日期、换入换出的账号和理由。11-30 的 v4 已标“已稳定”，之后只在出现明显高信号新账号或名单里有人长期不发帖时才换人。把简短中文摘要发给用户；没有调整就不发消息。现有 X 工具不能列出 Vitalik 的 following，用公开 X 读取工具和其他真实来源。

## 禁止

- 不把 token、secret、account ID 写进文件或公开仓库，不放进 GitHub secrets。
- 不动 blog.mushroom.cv、Workers、route、DNS 或 zone 设置；不用 Cloudflare 的 Git 集成。
- 不要用旧的 store 副本或旧的分离 git 目录发布；只在 `/workspace/ethereum-research-bot` 这个 clone 里改文件。

## 回滚

- 内容写错：改仓库对应文件，重新运行 publish.sh。
- 线上出问题：Cloudflare Pages 控制台回滚到上一个部署，或 `git revert` 后重新 publish。
