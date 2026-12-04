# X 信息源名单变更记录

## v1（2026-11-11，Asia/Bangkok UTC+7）

### 名单来源：替代方案（不是 Vitalik 的完整 following 列表）
- 已检查的工具：Grok Bot 内置 `x` 命名空间（get_users_by_username、get_users_posts、search_posts_all 等）与用户连接的 `user-X` plugin。`user-X` 只有 `get_users_me_following`（只能列出已登录用户自己的关注），没有“列出任意账号 following”的工具，因此无法直接拉取 @VitalikButerin 的关注列表（他资料显示 following_count = 551，查询时间 2026-11-11 09:20 UTC+7）。
- 尝试读取 Vitalik 公开拥有的 X Lists（get_users_owned_lists）：返回 0 个列表。
- 因此 v1 候选池由两部分组成：
  1. **Vitalik 互动抽样**：拉取他 2026-01-03 到 2026-11-11 之间的 236 条推文（时间线接口 + 全量搜索按月份抽样，不是全部推文），统计其中被提及、回复、转推的账号（共 141 个），筛掉与以太坊研究无关的账号（AI、生物、政治、个人闲聊等）。
  2. **公认的以太坊研究者、核心开发者与机构账号**：基于公开身份（EF、Ethlabs、各客户端团队、ACD 协调人、EIP 编辑、ETHBEAT、数据站点、媒体等）补充，并逐个用 X API 核验账号存在、简介与最近发帖时间。不存在、改名、已停用或明显错号的账号（如 @l2beat 已迁到 @ethbeat_org、@EthereumJS 已停用、@Flashbots 查到的是无关账号）未纳入。
- 共核验 146 个有效候选，取总分前 100。落选的 46 个保存在 `data/x_candidates_cut.csv`，便于下次调整。

### 打分方法
- 相关度（1 到 10，人工判定）：与以太坊协议研究、核心开发、EIP/ACD、L2 与数据追踪的直接程度。
- 活跃度（1 到 10，按数据计算）：0.7 × 最近一次发帖距今的分档（≤1 天 10 分，≤3 天 9，≤7 天 8，≤14 天 7，≤30 天 5，≤90 天 3，其余 1；发帖时间由 most_recent_post_id 的 snowflake 时间戳换算）+ 0.3 × 年均发帖量分档（≥1000 条 10，≥400 条 8，≥150 条 6，≥60 条 4，其余 2）。
- 信号质量（1 到 10，人工判定）：原创技术内容比例、一手信息比例、噪音（营销、闲聊）多少。
- 总分 = (0.45 × 相关度 + 0.25 × 活跃度 + 0.30 × 信号质量) × 10，满分 100。
- 入选理由中注明了该账号在 Vitalik 推文抽样里被提及/回复/转推的次数，以及最近发帖日期。

### 已知局限
- 不是 following 列表，可能漏掉 Vitalik 关注但很少互动的研究者。
- 相关度与信号质量为人工判断，后续会根据日报实际产出（哪些账号贡献了有效信息）调整。
- 少数高相关账号因近期不活跃而落选（如 @EthMagicians、@dannyryan、@yoavw、@_SamWilsn_、@PrivacyEthereum、@go_ethereum），在 cut 文件中保留。

### 复现
- 原始数据与脚本在 `data/`：users.json（账号元数据）、vposts.json（Vitalik 推文抽样）、manual.txt（人工评分）、score.py（计算脚本，在 ethereum-research 目录下运行）。

## v2（2026-11-16，Asia/Bangkok UTC+7，第 1 次每周微调）

### 数据刷新
- 仍无法直接列出 @VitalikButerin 的 following（用户的 X plugin 只有 get_users_me_following；他的 following_count 仍为 551）。本周用公开 X 读取工具重新拉取了 148 个在册与候选账号的资料与最近发帖时间（2026-11-16 10:15 UTC+7），并读取 Vitalik 2026-11-11 至 11-16 的 13 条推文（保存为 data/vposts_2026-11-11_to_11-16.txt），外加一次重点话题（AA、EIP-8141、EIP-7702、gas repricing）的 X 搜索，以及 11-12 至 11-16 日报中引用过的 X 账号。

### 打分规则调整
- 重点话题加权：账户（AA、7702、4337）、gas 重新定价、隐私方向的账号总分 +3（yoavw、AndyGuzmanEth、PrivacyEthereum、decentrek、aztecnetwork、ameensol、zooko、lightclients、danceratopz、EIPsInsight），对应 preferences.md 的重点话题。
- 稳定性加成：在任账号排序时 +4（只影响排序，不改显示总分），避免因“最近一次发帖相差一两天”造成的无意义换人。下周以 data/prev_top100.txt（即本周名单）作为在任名单。

### 换入（3）
- @danceratopz：EF 协议测试（STEEL），组织 Glamsterdam gas 重新定价的应用开发者与审计方沟通会，2026-11-15 被 Vitalik 转推；最近发帖 2026-11-14。总分 83.0。
- @ethdotorg：ethereum.org 社区账号，属于核心来源；v1 时最近发帖为 2026-10-23 而落选，本周恢复活跃（最近发帖 2026-11-16）。总分 76.5。
- @EIPsInsight：追踪 EIP/ERC 状态、ACD 决策与升级进展，直接服务账户和 gas 相关 EIP 跟踪；最近发帖 2026-11-15。总分 75.0。

### 换出（3）
- @ErigonEth（67.0）、@lodestar_eth（67.0）：客户端官方账号，内容以版本发布为主，本周活跃度分下降后排在最末；客户端动态仍可经 ethPandaOps、ACD 会议和 GitHub 获得。
- @hudsonjameson（67.5）：社区/公共物品方向，与重点话题关联较弱。
- 三者都保留在 data/x_candidates_cut.csv。

### 评估过但未加入
- @ryanberckmans（本周日报引用 1 次）：社区成员/投资者视角，发帖量极大，信号较杂。
- @pashak17（本周日报引用 1 次）：链上数据评论账号，账号较新、与协议研究关联弱。
- Vitalik 本周提及的 @Fatalmeh、@tracewoodgrains、@sohamsankaran 等：话题与以太坊研究无关。
- @yoavw（ERC-4337）：加权后总分 70.5，但已 61 天未发帖，暂留候选池。

### 稳定性
- 本周换了 3 个（3%），名单尚未标记稳定；若下周再次几乎无变化（≤2 个），连续两周即标记为已稳定。

## v3（2026-11-23，Asia/Bangkok UTC+7，第 2 次每周微调）

### 数据刷新
- 仍无法直接列出 @VitalikButerin 的 following：用户的 X plugin 仍只有 get_users_me_following，公开 X 读取工具不提供 following 列表；他的 following_count 仍为 551（查询时间 2026-11-23 10:25 UTC+7）。
- 用公开 X 读取工具重新拉取 manual.txt 中全部 148 个在册与候选账号的资料与最近发帖时间（2026-11-23 10:25 UTC+7）。
- 读取 Vitalik 2026-11-16 至 11-23 的 14 条推文（data/vposts_2026-11-16_to_11-23.json）。本周提及的新账号（@Leo_Glisic、@cz_binance、@merlijn33、@0xSero、@i3uuve1、@kay_myg、@YuriSez、@samuel_kiri98）多为回复闲聊或与以太坊研究无关，未加入；@Leo_Glisic（mechanism designer）只有一次关于哈希签名的回复，信号不足，先观察。
- 统计 11-17 至 11-23 日报引用的 X 账号：除 @eth_systems 外全部已在名单内。
- 重点话题 X 搜索（AA/EIP-8141/EIP-7702/ERC-4337、EIP-8037/gas 重新定价/Glamsterdam、以太坊隐私）：结果以营销、空投和泛资讯账号为主，没有找到新的高信号账号。

### 打分规则调整
- 新增不活跃门槛：超过 60 天未发帖的非在任账号不能入选（@yoavw 最近发帖 2026-09-15，已 68 天，加权后 70.5 分仍留在候选池）。
- 同分时在任账号优先，减少无意义的来回替换（例如上周换出的 @ErigonEth 本周 69.5 分，与在任账号含稳定性加成后的排序分相同，不换回）。
- @eth_systems 加入重点话题（隐私）加权 +3。

### 换入（1）
- @eth_systems（EthSystems）：前 EF 机构隐私工作组，做面向机构的以太坊保密系统，2026-11-17 与 @ethdotorg 一起发布机构隐私指南，已被 11-18 日报引用；最近发帖 2026-11-20。总分 75.5（含隐私加权 +3）。

### 换出（1）
- @norswap（65.5）：L2/协议工程评论，最近发帖 2026-11-14，活跃度分从 9 降到 7，与重点话题（账户、gas、隐私）关联较弱；保留在 data/x_candidates_cut.csv。

### 稳定性
- 本周只换了 1 个（1%），属于“几乎没有变化”。上周换了 3 个，因此还不满足连续两周；若下周变化仍 ≤2 个，即标记名单已稳定。

## v4（2026-11-30，Asia/Bangkok UTC+7，第 3 次每周微调）

### 数据刷新
- 仍无法直接列出 @VitalikButerin 的 following：用户的 X plugin 只有 get_users_me_following，公开 X 读取工具不提供 following 列表。
- 用公开 X 读取工具重新拉取 manual.txt 中全部 148 个在册与候选账号的资料与最近发帖时间（2026-11-30 10:20 UTC+7），写入 data/users.json。
- 读取 Vitalik 2026-11-23 至 11-30 的 21 条推文（data/vposts_2026-11-23_to_11-30.json）。本周与以太坊相关的提及/转推：@kevaundray（Keccak-256 作为哈希密码学推荐、后量子进展，已在名单）、@CPerezz19（SETCODEFROM 加固，新）、@adietrichs、@StarkWareLtd（已在名单）。其余提及（@slatestarcodex、@Gabe_cc、@Noahpinion、@tracewoodgrains、@IvanVendrov、@ben_j_todd、@RuxandraTeslo、@yq_acc、@devanshmehta）多为 AI/社会话题讨论，未加入。
- 11-24 至 11-30 日报引用的 X 账号中，名单外只有 @projecteleven（后量子安全公司），与重点话题关联弱，未加入。
- 重点话题 X 搜索（EIP-8037/SETCODEFROM/EIP-8141、EIP-7702/ERC-4337/原生 AA、以太坊隐私）：结果仍以营销与项目推广账号为主，没有新的高信号账号。

### 打分调整
- 新增 @CPerezz19 到 manual.txt，归入重点话题（账户）加权 +3。
- @bertcmiller 信号质量 7 → 5：复核原创帖发现近半年原创很少，近期以 AI/科幻话题为主（否则他会因活跃度分 10 挤进名单）。

### 换入（1）
- @CPerezz19（CPerezz）：EF 密码学/ZK 工程师，2026-11-27 发帖说明正在加固 SETCODEFROM（后量子账户迁移相关 opcode，尚未 SFI），被 Vitalik 转推；另发 EEST reorg 测试套件等一手信息。个人账号夹杂较多西语政治闲聊，信号质量记 6。最近发帖 2026-11-30，总分 79.5（含账户加权 +3）。

### 换出（1）
- @tkstanczak（68.0）：前 EF 联合执行董事、Nethermind 创始人，现简介为在做 @complete2049，与重点话题关联弱；与 @jon_charb 同分排在最末。保留在 data/x_candidates_cut.csv。

### 稳定性
- 本周只换了 1 个（1%），上周也只换了 1 个，连续两周变化 ≤2 个：**名单已稳定（2026-11-30）**。之后每周微调只在有明确高信号新账号或在册账号长期不活跃时才换人。
