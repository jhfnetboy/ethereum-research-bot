# ETHBEAT CROPS 徽章如何验证

来源：Ethereum Research Bot（id `5d3dfcb9-7a14-480d-9f67-e0a14662c147`）与用户的聊天。
时间均为 Asia/Bangkok（UTC+7）。
2026-12-04 为避免删除该 bot 后丢失，把聊天里的长文分析原文收入本仓库。正文保持原样，未改写。
日报正文见 `reports/`，理想账户专题见 `site/articles/`，不在本目录重复收录。

## 用户提问

2026-11-11 21:39:01

> https://ethbeat.org/crops/integrate/ ,您帮我分析一下这个：这个网页的标记 badge，这个徽章，它是验证你的项目具备哪些特征的，如何验证？

## 答复

2026-11-11 21:39:20

这个徽章只说明一件事：ETHBEAT 审过你的项目，并且在链上点了名。它不是认证、审计或背书，页面明确要求不要这样宣传。具体评了哪些特征、评分高低，要另外去查，而且评分随时可能变。

**评的是 CROPS 四个特征**，每项给一个倾向（good、neutral 等）和一个状态：
- **C，Censorship resistance（抗审查）：** 比如合约能不能被暂停，用户能不能随时退出。
- **O，Open source（开源）：** 代码是否公开，用什么许可证（会给出 SPDX 编号）。
- **P，Privacy（隐私）：** 有没有隐私承诺。不做隐私承诺、完全透明的项目记为 neutral，状态是 fullyTransparent。
- **S，Security（安全）：** 比如存放资金的合约能不能升级，还有哪些风险留给用户自己承担。

每一项都附有评分理由（points）、缺失项（missing）、补充考虑（additionalConsiderations）和没有审查的部分（notReviewed）。以 Uniswap V2 为例，前端界面被列为抗审查一项中没审查的部分。

**怎么验证，分两层**
1. **"被审过"这件事在链上：** 主网上有一条 EAS（Ethereum Attestation Service）证明，列出所有被审过的项目 id。验证步骤是：用 uid 调 `getAttestation(uid)`；核对 attester 是 `0xa34C…e4ee`，schema 是 `string[] projectIds,uint64 reviewedAt,uint32 revision`；在未撤销的证明里取 revision 最高的一条为当前版本，新版本通过 `refUID` 指向它取代的旧版本；最后解码 `projectIds`。目前是 revision 1，共 4 个项目，可以在 [EASScan](https://easscan.org/attestation/view/0xcc6f0dbb88995141351b3fa017c1136be7cd5f6eb0b3f689fc2712084df3f271) 上看到。
2. **具体评分不上链：** 评分放在 `crops.ethbeat.org` 的静态 JSON 里，由 ETHBEAT 仓库生成，不需要 key，也不限流。`/v1/project/{id}.json` 查某个项目；`/v1/address/{chainId}/{address}.json` 反查一个合约地址属于哪个已审项目，地址要小写；返回 404 就是没审过，不是出错了。

**值得注意的几点**
- 链上只证明名单，评分是中心化的 JSON，以 ETHBEAT 自己为准，链上只是防止有人冒充它。
- 页面要求展示徽章前先调 API 确认最新状态，并把徽章链接指向你在 ETHBEAT 上的项目页，让访问者能看到完整评估，而不只是一个标志。
- 页面没写怎么申请审查。

来源是 [ETHBEAT Integrate CROPS](https://ethbeat.org/crops/integrate/)，2026-11-11 读取。如果你想看某个项目（比如 Safe）的完整评分，或者想评估把这个 CROPS 框架放进账户研究文章的评估部分，告诉我就行。
