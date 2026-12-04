# blog.mushroom.cv/ethereum 接入方案

本文件记录只读调查结论，以及拟议的 Worker 反向代理方案。在执行条件全部满足并得到确认之前，不要创建 Worker、route，也不要修改博客项目、DNS 或 zone。

## 调查结论（只读）

调查时间：2026-11-11，Asia/Bangkok（UTC+7）。Cloudflare 账号为当前 token 可见的账号 `<Cloudflare 账号名已隐去>`。

### 博客当前部署方式

- `blog.mushroom.cv` 由 Cloudflare Pages 项目 **`blog-mushroom`** 提供，默认域名是 `blog-mushroom.pages.dev`，自定义域名是 `blog.mushroom.cv`。
- 站点生成器是 Astro v6.1.3，标题为 Mycelium Protocol Blog。
- Pages 项目的 `source` 为 `null`，没有连接 Git 自动部署。最近的生产部署触发类型是 `ad_hoc`（直接上传，相当于 `wrangler pages deploy`），`build_command` 为空，`destination_dir` 为 `dist`。部署元数据里带有 git branch / commit，说明源码在某个 git 仓库里本地或 CI 构建后再上传，但 Cloudflare 侧看不到该仓库地址。用公开 GitHub 搜索当日 commit 未找到公开仓库，推测是私有仓库。
- 最近一次生产部署时间（UTC）：2026-11-10 16:19:50，说明是 2026-11-10 23:19（Asia/Bangkok）。
- 项目 `uses_functions` 为 true。生产环境有 KV 绑定 `BLOG_SEARCH_KV`，以及用于博客搜索的环境变量名（此处只记录名称，不记录值）：`BLOG_SEARCH_PASSWORD`、`BLOG_SEARCH_SESSION_SECRET`、`CF_ANALYTICS_TOKEN`。
- 部署文件清单里没有 `/ethereum` 或 `/ethereum/index.html`。站点地图里只有一篇博客文章 `/blog/ethereum-post-quantum-roadmap-poseidon-exit-hash-friendly-snark/`，不是 `/ethereum` 路径。

### `/ethereum` 当前状态

- `https://blog.mushroom.cv/ethereum`、`/ethereum/` 以及一个不存在的路径（例如 `/this-path-should-not-exist-xyz123`）都返回 **HTTP 200**，正文与首页完全相同。
- 也就是说：路径下没有独立内容，但并不是 404，而是未知路径回落到首页。这是执行条件里「没有任何内容（404）」未成立的原因。

### 现有 Worker 与 route

- 当前账号下 `GET /accounts/.../workers/scripts` 返回空列表，没有已部署的 Worker 脚本。
- 当前账号 `GET /zones` 成功但结果为空，看不到 `mushroom.cv` 这个 zone。因此无法在本账号列出该 hostname 上的 zone Worker routes，也无法在不改 zone 归属或权限的前提下，直接绑定 `blog.mushroom.cv/ethereum` 的 route。
- 自定义域名已经挂在 Pages 项目上。zone 可能在另一个 Cloudflare 账号，或当前 token 没有 Zone 读权限（但 zones 接口返回的是成功的空列表，更像是本账号没有这个 zone）。
- 结论：条件「zone 上没有冲突 route」无法在本账号完整核实；条件「不需要修改现有 zone 设置」也无法保证，因为要绑 route 通常需要 zone 在同一账号且具备 Workers Routes 权限。

### 首页与其他页面的改前快照（只读，供以后对照）

以下为 2026-11-11 调查时的响应，创建任何 route 之前记录：

- `https://blog.mushroom.cv/`：HTTP 200，`text/html`，约 1,252,988 字节，MD5 `84a825ca0aa226c6c7267bd585d2fc0f`，title 为博客首页。
- `https://blog.mushroom.cv/ethereum`：HTTP 200，正文与首页相同（同一 MD5）。
- `https://blog-mushroom.pages.dev/`：HTTP 200，正文与自定义域名首页相同。

（详细对照页可在执行前再抓一次 `/search/`、一篇现有文章和 `/rss.xml`。）

## 拟议方案（尚未执行）

只维护一份页面，部署在 Pages 项目 `ethereum-research-bot`。博客 `/ethereum` 不单独放文件，而用一个新 Worker（建议名 `ethereum-proxy`）做反向代理。

### 拟议配置变更（仅这些）

1. 新建 Worker 脚本 `ethereum-proxy`，代码见 `workers/ethereum-proxy.js`。
2. 绑定且仅绑定两条 route：
   - `blog.mushroom.cv/ethereum`
   - `blog.mushroom.cv/ethereum/*`
   不要使用 `blog.mushroom.cv/ethereum*`，以免将来和以 ethereum 开头的其他路径冲突。
3. 不修改 `blog-mushroom` Pages 项目、不改 DNS、不改其他 Worker、不加自定义域名到新 Pages 项目。

Worker 行为：

- 把 `/ethereum` 301 到 `/ethereum/`，保证相对路径不会解析到博客根路径。
- 把 `/ethereum/` 和 `/ethereum/foo` 转到 `https://ethereum-research-bot.pages.dev/` 与 `/foo`。
- 若上游返回指向 `ethereum-research-bot.pages.dev` 的 `Location`，改写为博客域名加 `/ethereum` 前缀。
- 页面本身使用相对路径，同一套 `dist/` 在两个地址下都可以工作。

### 风险

- **zone 不在本账号**：这是当前最大阻塞。若 zone 在别处，本账号创建的 Worker 绑不上 `blog.mushroom.cv` 的 route。需要在拥有该 zone 的账号里创建，或把 zone/权限补齐后再做。
- **未知路径目前是首页 200**：上线后 `/ethereum` 将不再显示博客首页，而是日报站点。博客首页 `/`、文章 `/blog/...`、`/search/` 不应受影响，但需要上线后对照改前快照。
- **博客已有 Pages Functions 和搜索 KV**：route 只覆盖 `/ethereum` 与子路径，不应抢走 `/search/` 或其他 Functions。若误写成更宽的 pattern，可能打断博客搜索。
- **相对路径与尾部斜杠**：若 `/ethereum` 不重定向到 `/ethereum/`，首页上的 `./styles.css` 会错误请求 `https://blog.mushroom.cv/styles.css`。草稿里已做 301。
- **后续博客重新部署**：因为内容不进 `blog-mushroom` 仓库，博客的 ad hoc 部署不会覆盖日报。只要 route 还在，代理就还在。

### 回滚方式

1. 删除这两条 Worker route（首选，立刻恢复 `/ethereum` 的原行为，即回落到博客首页）。
2. 如不再需要，再删除 Worker 脚本 `ethereum-proxy`。
3. 不要用改博客仓库或重新部署 `blog-mushroom` 来回滚，那样既慢，也容易误伤博客本身。

执行前应再次保存 zone route 快照，以及首页、一篇文章、`/search/`、`/rss.xml` 的状态码和校验和。若上线后这些对照页有任何异常，立即删除新 route。

## 当前为什么还不能执行

要创建 Worker 并绑 route，需要同时满足：

1. 博客部署方式已查清：已满足。
2. 现有 `/ethereum` 没有任何内容（404）：不满足。该路径没有独立内容，但返回 200 且正文等于首页。
3. zone 上没有冲突或重叠的现有 Worker route：无法在本账号核实，因为看不到 `mushroom.cv` zone。
4. 不需要修改任何现有 Worker、Pages 项目、DNS 或 zone 设置：很可能不满足，因为绑定 route 需要 zone 访问；把 zone 纳入本账号或改 DNS 都会超出这条限制。

因此目前只保存方案，不创建 Worker，不绑定 route。
