# PWE Studio v10.22.6 — Handoff 索引（2026-08-16 起按 AI 分目录）

> 首标题始终点名当前版本 —— `test_release_ledger.py` 据此机器强制「索引不过期」；
> 每次发布随四层身份表一起更新。

> 本文件从 505KB 单文件瘦身为**索引 + 当前身份**。历史内容一字未改，按原顺序拆入
> `docs/handoff/`；拆分经字节保真校验（拼回 == 原文件 SHA-256）。
>
> **新惯例：按 AI 分目录写轮次文件，不再向本文件追加叙事。**
> - Claude（Fable）：`docs/handoff/claude/YYYY-MM-DD-主题.md`，一轮一文件。
> - codex 时代存档（只读）：`docs/handoff/codex/`，`index.md` 列全部 95 节。
> - 每轮结束只回本文件做两件事：更新下方「当前四层身份」表、更新「最新轮次」指针。
> - 其余纪律不变：Source / Package / Production / Backup 四层分别记录；docs-only
>   closure 不得写成已部署运行时代码；发布必经 STOP GATE。

## 等 Lee

- **[决定] 2026-10-18 安全审计里一项可选的网络加固** — 推荐：先查清每个域名是否都经 Cloudflare，再决定做不做；细节在本机 `docs/security/` · 不定会卡住：保持现状，已上线的修复不受影响 · 自 2026-10-18
- **[决定] pwe-clinic 是否照搬 Studio 的迁移 0050** — 推荐：照搬，在 Clinic 的会话里做，迁移前备份 · 不定会卡住：两个产品线的数据库层保护不一致 · 自 2026-10-18
- **[决定] 流水和同意记录要不要在数据库层面锁死（收回应用角色对 `credit_transactions`、`student_publication_consent_events`、`audit_logs` 的修改和删除权限）** — 推荐：做，先查清租户清除和归档恢复要用哪个角色删这些行 · 不定：「只增不改」只靠代码自觉，数据库不拦 · 自 2026-10-22
- **[决定] 手动校准余额要不要强制填写原因** — 推荐：要，后台加一个必填原因，接口没有原因就拒绝 · 不定：页面只能写「目前不要求原因」 · 自 2026-10-22

## 当前四层身份（v10.22.6，2026-12-03 · **已发布、已部署**）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话。发布由 Lee 2026-12-03 在本会话授权：「推送 部署」。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `246c45586148435d84d2fe32f5c29ecec794104d`，已在 `origin/main`。内容：`af9320c` 公开页面内联脚本里的工作室名称改用 `script_json()` 编码。**零迁移**。local gate `All checks passed`，pytest 2752 passed / 41 skipped；CI gate 在同一提交上通过（run 47058820424）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.6.tar.gz`，SHA-256 `2fd625ce2dabcb57170d1554a0bd88403eab62041617273b089f6182b1f5dfe1`，`BUILD_INFO` commit `246c455…`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.6.tar.gz`，SHA-256 `07743664d8798195e434cb25b36d8bafc91538b228930b3ec0d0e1ef788e8683`，`BUILD_INFO` commit `246c455…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.22.6**（Oracle ARM，commit `246c455`）。2026-12-03 由 `bash deploy/oracle/pwestudio_arm.sh deploy 246c45586148435d84d2fe32f5c29ecec794104d` 部署，脚本末行 `Deployed: 246c45586148 as v10.22.6`；深健康 `appVersion=10.22.6`、`db=ok`、`mode=saas`、`workspaces.stale=0`（5 个租户），磁盘 24.1%。 |
| Backup / migration | **本版零迁移**。主机最近一次定时备份 2026-12-03 03:16 AEDT，`db exit=0`。 |

### 部署后验收（生产实测，2026-12-03）

| 验的东西 | 结果 |
|---|---|
| 公开页面 | `lets-paint-showcase`、`music-studio-showcase` 的报名、作品、课表页共 6 页都是 200，每页的工作室名称照常 |

### 这次不声称的

- **浏览器矩阵没有跑。** 本机的 Playwright 浏览器不在了。本版只改名称的编码方式，验收用的是深健康和 6 个公开页面。

## 上一版四层身份（v10.22.5，2026-11-27 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话。发布由 Lee 2026-11-27 在本会话授权：「推送」「发」。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `953fbcb3a0bbaba244593342bf2f57a9d120766b`，已在 `origin/main`。内容：`d5b3079` 把 `blog` 加进 `RESERVED_SLUGS`。**零迁移**。local gate `All checks passed`，pytest 2745 passed / 41 skipped；CI gate 在同一提交上通过（run 45832073057）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.5.tar.gz`，SHA-256 `0f0dbaf10263443819ae07ba622cefbd89b4f5dbe7d24b9fec09bf26a4083793`，`BUILD_INFO` commit `953fbcb…`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.5.tar.gz`，SHA-256 `b202be87eef1ab2e54442d34ad820742166e08772af530dd3d91dd0e0544f890`，`BUILD_INFO` commit `953fbcb…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.22.5**（Oracle ARM，commit `953fbcb`）。2026-11-27 由 `bash deploy/oracle/pwestudio_arm.sh deploy 953fbcb3a0bbaba244593342bf2f57a9d120766b` 部署，脚本末行 `Deployed: 953fbcb3a0bb as v10.22.5`；深健康 `appVersion=10.22.5`、`db=ok`、`mode=saas`，磁盘 23.7%。运行中的容器里 `workspaces.py:83` 是 `"blog",`。 |
| Backup / migration | **本版零迁移**。主机最近一次定时备份 2026-11-26 03:15 AEDT，`db exit=0`；下一次 2026-11-27 03:16 AEDT。 |

### 部署后验收（生产实测，2026-11-27）

| 验的东西 | 结果 |
|---|---|
| 公开地址 | `/blog/`、`/zh/blog/`（pwe-house）、`/studio`、`/lets-paint-showcase` 都是 200 |

### 这次不声称的

- **浏览器矩阵没有跑。** 本机的 Playwright 浏览器不在了（`playwright install` 提示缺失）。本版只改一个保留字，验收用的是深健康、公开地址和容器里的代码。
- **没有在生产上试建一个叫 blog 的租户。** 拒绝路径由 `test_public_site.py` 覆盖。

## 上一版四层身份（v10.22.4，2026-10-22 · 已发布、已部署）

> 操作者：Claude 会话。发布（含部署）由 Lee 2026-10-22 在会话里授权：「批准」。
> 起因：PWE Assist 照着首页的话告诉访客「余额不能改、每次变动记录原因」；PWE House 会话先发现，PWE Assist 会话转来，本会话在代码里核实。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `b6883390fe5b979cf5da788d85bad2514171efbe`，已在 `origin/main`。内容：首页一张卡、手册第 05 章的余额说法（`d3e28de`），`test_balance_claims.py`。**零迁移**。local gate `All checks passed`，pytest 2695 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 39610770065）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.4.tar.gz`，SHA-256 `9b5f246e2939289046c927c1454f5c87e0a7cebd5c0fa189636b961c67df3295`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.4.tar.gz`，SHA-256 `94fea1abe0f386baa37a8353fbcd81ae461322aaf73e72818f78a60b9ca91825`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（`b688339…`）。 |
| Production | `pwestudio.online`，Oracle ARM，commit `b688339`，v10.22.4。 |
| Backup / migration | **本版零迁移**。 |

### 部署后验收（生产实测，2026-10-22，v10.22.4）

| 检查 | 结果 |
|---|---|
| `/v1/health` | `appVersion=10.22.4` |
| 首页 `/studio`、`/zh/studio/`，手册 `/manual/`、`/zh/manual` | 新说法各出现 1 次；旧说法（「sum of its entries」「每一笔流水之和」）0 次 |
| Assist 知识 | `version.json` 是 `10.22.4-71533fa7`；`knowledge.zh.txt` 无旧说法，「手动校准」2 次；版本号已告诉 PWE Assist 会话 |

### 关于测试数

本机 local gate 在 worktree 里跑出 2695 passed，v10.22.3 记录的是 2741。差额来自 `test_python_version_floor.py`：它扫描仓库下所有 `.py` 文件，主检出里有 24 个未进 git 的本地脚本，每个多 2 条。worktree 是干净检出，所以少这些。不是测试丢失。

## 上一版四层身份（v10.22.3，2026-10-18 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话。部署由 Lee 2026-10-18 授权：「按照你的推荐 执行 提交 合并 部署」（推荐是单独发一版，部署前手动备份）。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `5778d17389ec9da073ee091292af3a997f2db06f`，已在 `origin/main`。内容：`a1d3e91` 迁移 0050，40 条租户表之间的外键改为包含 `tenant_id`，11 张父表加 `UNIQUE (tenant_id, id)`。**一次迁移，不改数据**。local gate `All checks passed`，pytest 2741 passed / 41 skipped；CI gate 在同一提交上通过（run 39098138649）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.3.tar.gz`，SHA-256 `274bdb2ab3beb7362d6890438e9ee1e1a91fc7f280b16df9dc4cef7ebe6ca899`，`BUILD_INFO` commit `5778d17…`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.3.tar.gz`，SHA-256 `9d576454f0fe55857529b64c44e428bf03e786543cf5fc4f3a9cfd173b3b4848`，`BUILD_INFO` commit `5778d17…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.22.3**（Oracle ARM，commit `5778d17`）。2026-10-18 由 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR=5778d17389ec9da073ee091292af3a997f2db06f bash deploy/oracle/pwestudio_arm.sh deploy 5778d17389ec9da073ee091292af3a997f2db06f` 部署，脚本末行 `Deployed: 5778d17389ec as v10.22.3`；应用日志 `applied 0050_tenant_scoped_foreign_keys.sql`。深健康 `appVersion=10.22.3`、`db=ok`、`mode=saas`，磁盘 21.2%。 |
| Backup / migration | 部署前跨租户计数（生产，只读）：40 条外键、1,143 行、跨租户 0 行。部署前手动备份：`/var/log/pwe-backup.status` 新增 `2026-10-18T15:47:39+11:00 db exit=0`。部署后查 `pg_constraint`：租户表之间不含 `tenant_id` 的外键 0 条；`schema_migrations` 最新为 `0050_tenant_scoped_foreign_keys.sql`。 |

### 部署后验收（生产实测，2026-10-18）

| 验的东西 | 结果 |
|---|---|
| 浏览器矩阵 | 642 条断言、0 失败、21/22 页。`cms_roster_teacher` 仍跳过：直连 403，浏览器登录 401 |
| 外键 | 租户表之间不含 `tenant_id` 的外键 0 条；以 `(tenant_id, …)` 开头的外键共 80 条 |

### 这次不声称的

- **生产上没有做写入验证。** 矩阵只读。写入路径（签到、充值、排课）的验证来自 local gate 和 CI gate。
- **pwe-clinic 没有做这个迁移。** 表结构同源，大概率有同样的 40 条外键，没有核实。

## 上一版四层身份（v10.22.2，2026-10-18 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话。合并 PR #5 与部署由 Lee 2026-10-18 授权：「按照你的推荐 执行 提交 合并 部署」。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `a64c5e6aa5ce7a8c2167fd75917c4735b149604c`，已在 `origin/main`。内容：PR #5 两处输入校验（`bcea712`、`638a47c`）；`e461175` 旧版保存拒绝非有限数；`ac3fd50` 测试归还登录次数。**零迁移**。local gate `All checks passed`，pytest 2735 passed / 41 skipped；CI gate 在同一提交上通过（run 39097402689）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.2.tar.gz`，SHA-256 `ee19c3a9c0f4636b6d9ad1c28164452e4791389867938c066d52262c2423a4cd`，`BUILD_INFO` commit `a64c5e6…`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.2.tar.gz`，SHA-256 `0601fceb2a3d97419031a0534ad1ea6cffb6e822c4c9116baece6a3c192f2d08`，`BUILD_INFO` commit `a64c5e6…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.22.2**（Oracle ARM，commit `a64c5e6`）。2026-10-18 由 `bash deploy/oracle/pwestudio_arm.sh deploy a64c5e6aa5ce7a8c2167fd75917c4735b149604c` 部署，脚本末行 `Deployed: a64c5e6aa5ce as v10.22.2`；内部与公网深健康 `appVersion=10.22.2`、`db=ok`、`mode=saas`，磁盘 20.5%。浏览器矩阵 642 条断言、0 失败、21/22 页（`cms_roster_teacher` 仍跳过）。 |
| Backup / migration | **本版零迁移**。主机最近一次定时备份 2026-10-18 03:18 AEDT，`db exit=0`。 |

## 上一版四层身份（v10.22.1，2026-10-14 · 已发布、已部署）

> 操作者：Claude 会话。发布（含部署）由 Lee 2026-10-14 授权：「修一下费用估算，然后整理文档提交同步 部署」。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `e1df72ed5ffea28504e6106d146eef6bdefb2be1`，已在 `origin/main`。内容：起草费用估算算上缓存写入（`d0261a7`）；两份设计文档写明实际上线的情况。**零迁移**。local gate `All checks passed`，pytest 2664 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.1.tar.gz`，SHA-256 `6e9ec67b2a5aab6c2fbce1a793addd636edb46f3f4a183d547cbe37999ce451d`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.1.tar.gz`，SHA-256 `67f03b50b8c22151f2fa5ec0e0f9f965a09eec3d7f849aabd8fb996c7fcdb55f`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（`e1df72e…`）。 |
| Production | `pwestudio.online`，Oracle ARM，commit `e1df72e`，v10.22.1。健康 `10.22.1` / `db=ok` / 5 个租户。起草密钥仍在（容器内检查为真）。 |
| Backup / migration | **本版零迁移**。 |

### 部署后验收（生产实测，2026-10-14，v10.22.1）

| 检查 | 结果 |
|---|---|
| 容器内合成起草一次（Haiku 5.5） | 未缓存输入 149、缓存写入 706、缓存读取 0、输出 173；估算 190 微美元，含缓存写入（修复前同样的请求估为 95） |
| 草稿 | 无对不上的数字 |

### 这次不声称的

- 登录后的界面路径仍只在本机验证过。

## 上一版四层身份（v10.22.0，2026-10-14 · 已发布、已部署）

> 第 1–9 步已执行，本表由实测回填。
> 操作者：Claude 会话。发布（含第 8 步部署）由 Lee 2026-10-14 在会话里授权：「按照你的建议 开始执行」。
> 轮次文件：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`（追加各节）。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `0e6a86c35b550f5425b007a0ececbfc79dce5f86`，已在 `origin/main`。内容：Claude 起草，默认模型 Haiku 5.5。**零迁移**。local gate `All checks passed`，pytest 2662 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38554201731）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.22.0.tar.gz`，SHA-256 `aead8473e7628a1783238137fd32647dd01d4a48d07678bc05b7209af67d52eb`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.22.0.tar.gz`，SHA-256 `50cf7774dbdda29fb072ec77a9a04a6375f590b2104cefdbecc69e4c0a5ad694`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（`0e6a86c…`）。 |
| Production | `pwestudio.online`，Oracle ARM，commit `0e6a86c`，v10.22.0。镜像构建日志：`anthropic-1.13.0` 及其依赖安装成功。 |
| Backup / migration | **本版零迁移**，没有设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。 |
| 运行时配置 | 2026-10-14 晚：Lee 在 Console 工作区 `pwe-studio-production`（月上限 US$5，「API总规划调度」建）里生成密钥，自己写进主机 `production.env` 的 `STUDIOSAAS_DRAFTING_API_KEY`（检查命令打印 1）。随后重新部署同一提交 `0e6a86c`，容器重建，健康 `10.22.0` / `db=ok`。 |

### 部署后验收（生产实测，2026-10-14，v10.22.0）

| 检查 | 结果 |
|---|---|
| 公开边缘深度健康 | `appVersion=10.22.0`，`db=ok`，`mode=saas`，`workspaces.stale=0`，`themes.unreadable=0`，5 个租户 |
| `/s/lets-paint-showcase/v1/drafting/settings`、`POST …/v1/drafts`（未登录） | 都是 401 |
| 隐私政策 | 英文有第十一节「AI drafting in the console」和「12 · Changes to this policy」；中文有「十一 · 在后台用 AI 起草消息」 |
| 服务条款、客户版本记录 | 有起草一段和 v10.22.0 条目 |
| Assist 知识 | `version.json` 的 commit 是 `10.22.0-7347fca6` |

### 这次不声称的

- 生产起草的验收是在容器里用合成记录直接调用服务做的（两次：Haiku 5.5，3.5 秒 / 2.1 秒，第二次读到 706 token 缓存，合计约 US$0.0003，草稿无编造数字）。没有走登录后的界面，也没有改任何租户的设置。
- 店主打开开关、按钮出现、审计写入这条界面路径，只在本机验证过。
- 应用记的单次费用估算漏算缓存写入（第一次少估约 US$0.00009）。下一版修。
- 没有在容器里单独执行 `import anthropic`；依据是构建日志的安装记录。路由只在有密钥时才导入它。
- 没有登录生产后台看设置页。

## 更早一版四层身份（v10.21.1，2026-10-14 · 已发布、已部署）

> 第 1–9 步已执行，本表由实测回填。
> 操作者：Claude 会话。发布（含第 8 步部署）由 Lee 2026-10-14 在会话里授权：「1. 发布」（第二次）。
> 轮次文件：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`（追加一节）。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `eafaab014ff80537fc2ca8dc799570e6a50c5272`，已在 `origin/main`。内容：「排了课连续缺席 3 次」（`c5a11d7`）。**零迁移**。local gate `All checks passed`，pytest 2615 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38530856586）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.21.1.tar.gz`，SHA-256 `48bbf8f15b15ff7fac755dbb2bec45028ef5cfc7562af3cd9544b566c4ba0b21`。作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.21.1.tar.gz`，SHA-256 `b275e927c8b1086e36ae51c93de0d9edeb084d3f2a06bad9fb95805c9308c24b`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（`eafaab0…`）。 |
| Production | `pwestudio.online`，Oracle ARM，commit `eafaab0`，v10.21.1。 |
| Backup / migration | **本版零迁移**，没有设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。当天 18:36 AEDT 为 v10.21.0 做的数据库备份 `exit=0`。 |

### 部署后验收（生产实测，2026-10-14，v10.21.1）

| 检查 | 结果 |
|---|---|
| 公开边缘深度健康 | `appVersion=10.21.1`，`db=ok`，`mode=saas`，`workspaces.stale=0`，`themes.unreadable=0`，5 个租户 |
| `/s/lets-paint-showcase/v1/students/missed-lessons`（未登录） | 401：路由存在，要求登录 |
| 客户版本记录 | 有 v10.21.1 条目 |
| Assist 知识 | `version.json` 的 commit 是 `10.21.1-c81a92e7` |

### 这次不声称的

- 没有在生产上登录看工作台的新一行，也不知道生产数据上会列出多少人。
- 没有核对生产上各租户是否记签到；不记签到的租户这一行不出现。

## 更早一版四层身份（v10.21.0，2026-10-14 · 已发布、已部署）

> 第 1–9 步已执行，本表由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话。发布（含第 8 步部署）由 Lee 2026-10-14 在会话里授权：「1. 发布」。
> 轮次文件：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `33c4e49f3d1690c423af0015476cab9ecf1fcb6a`，已在 `origin/main`。内容：日历订阅源（`103c539`）、工作台例外清单（`2e64c5b`）、约课保留名额（`73dc4a4`）。**两个迁移**：0048、0049，都只加不改。local gate `All checks passed`，pytest 2602 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38529071733）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.21.0.tar.gz`，SHA-256 `eac90b9914837d65ef5a3c24398355245436e12e662b334bf725bb75e0d714d2`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.21.0.tar.gz`，SHA-256 `ccd27628282bc809719cd9b93589845134c7ce8da073e1fcd8eb04ae5e895d95`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（`33c4e49…`）。 |
| Production | `pwestudio.online`，Oracle ARM，commit `33c4e49`，v10.21.0。 |
| Backup / migration | 部署前在主机上手动触发 `pwe-backup@db.service`：`Result=success`，`/var/log/pwe-backup.status` 新增 `2026-10-14T18:36:01+11:00 db exit=0`。再以 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR=33c4e49…` 放行。应用日志：`applied 0048_calendar_feed_token_lookup.sql`、`applied 0049_class_booking_holds.sql`，随后重配受限角色。这是迁到 Oracle 后第一次走带迁移的放行路径。 |

### 部署后验收（生产实测，2026-10-14，v10.21.0）

| 检查 | 结果 |
|---|---|
| 公开边缘深度健康 | `appVersion=10.21.0`，`db=ok`，`mode=saas`，`workspaces.stale=0`，`themes.unreadable=0`，5 个租户 |
| `/v1/public/calendar/forged-token.ics` | 404，`Calendar not found.`。说明受限角色能执行新函数（否则是 500） |
| `/v1/public/lets-paint-showcase/timetable` | 200，带 `seatsLeft` |
| 手册 `/manual/`、`/zh/manual` | 都是新的约课回答（48 小时保留） |
| 客户版本记录 | 有 v10.21.0 条目 |
| 演示租户公开课表页 | 回执脚本带保留时长一句 |
| Assist 知识 | `version.json` 的 commit 是 `10.21.0-77ff4c53` |

### 这次不声称的

- 没有在生产上登录后台。订阅卡片、工作台清单、保留时长设置、待处理列表的保留状态，只在本机验证过。原因：会话不使用生产账号。
- 没有在生产上真正提交一条约课申请，也没有生成真实的订阅链接。
- 没有用真实的手机日历订阅过。
- PWE Assist 的 Worker 何时读到新的 Assist 知识，没有查。

## 更早一版四层身份（v10.20.10，2026-10-10 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；发布（含第 8 步部署）由 Lee 在会话里授权（2026-10-10「加 然后不用通知」）。
> 轮次文件：`docs/handoff/claude/2026-10-10-assist-followups.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `7bdf3538c37734238a0f70fe82ad165d3d518d66`，已在 `origin/main`。进运行时的改动：`9a631a5` 隐私政策第十节加一句「谁会看到」，中英各一句。**零迁移**。local gate `All checks passed`，pytest 2575 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38048003468）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.10.tar.gz`，SHA-256 `1fbc940bb175a15ba5b95107bed40a8b103e1317bcd6858c76ec01b9ce604105`，`BUILD_INFO` commit `7bdf353…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.10.tar.gz`，SHA-256 `0a83453208c98048a79ecc9c3a022456be37b242ddf61c061e3ef8cf05f428c2`，`BUILD_INFO` commit `7bdf353…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.20.10**（Oracle ARM `pwe-arm`，commit `7bdf353`）。2026-10-10 22:22–22:23 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy 7bdf3538c37734238a0f70fe82ad165d3d518d66` 部署，脚本末行 `Deployed: 7bdf3538c377 as v10.20.10`。实测公网深健康：`appVersion=10.20.10`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 18.0%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-10 下午实测主机定时器：`pwe-backup-db.timer` 下一次 2026-10-11 03:19 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-10，v10.20.10）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 17.6%、公网 17.6%，同一台主机 |
| 隐私政策，英文页 | 有「people at PWE read the questions the assistant could not answer」 |
| 隐私政策，中文页 | 有「我们的人会读助手没答上的提问」 |
| 公开地址 | `/studio`、`/zh/studio/`、`/pricing`、`/manual/`、服务 FAQ、版本记录、`/lets-paint-showcase` 都是 200 |
| 版本记录页 | v10.20.10 的条目已在线上 |
| 窗口 | `/studio` 仍有 1 处加载脚本 |
| Assist 知识与 Worker | `version.json` 的 `commit` 是 `10.20.10-a63e0cbd`；`/v1/assist/health?site=pwe-studio` 的 `knowledge` 相同（部署后约一分钟读的） |

### 这次不声称的

- **「PWE 的人会读没答上的提问」这件事本身，本仓库没有核实。** 它描述的是 pwe-ai-bots 一侧的做法，文字由那边的会话提供。
- **不事先书面通知已订阅的工作室，是 Lee 2026-10-10 的决定。** 理由：这句话讲的是 product site 访客的助手提问，不涉及工作室的数据。
- **没有跑带登录的浏览器矩阵。** 这一版只加一句文字。
- **pwe-clinic 没有改。** 这一版不涉及安全、RLS、计费、Xero 或账务代码。

## 上一版四层身份（v10.20.9，2026-10-10 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；发布（含第 8 步部署）由 Lee 在会话里授权（2026-10-10「1. 同意 2. 我已经通知了 3. r2 也在cloudflare 大洋洲」）。
> 轮次文件：`docs/handoff/claude/2026-10-10-assist-followups.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `b73dea7b2eda0ae939592d6d762c73b7a33a92ae`，已在 `origin/main`。进运行时的改动都是文字：隐私政策第十节补上 Anthropic 删除期的第二个例外（`3dcb170`）；服务 FAQ 和隐私政策把加密备份副本的位置写成 Cloudflare 的大洋洲区域。**零迁移**。local gate `All checks passed`，pytest 2575 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38022179821）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.9.tar.gz`，SHA-256 `89ab5d9d62dbce0b3858bda9ac9d47f9b8a994e8f207f0ca91ad190c78effdbf`，`BUILD_INFO` commit `b73dea7…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.9.tar.gz`，SHA-256 `9a01ee5f5d261760a4602657ed00ee12f4f2324e7e9873a8c3065013fe6a928b`，`BUILD_INFO` commit `b73dea7…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.20.9**（Oracle ARM `pwe-arm`，commit `b73dea7`）。2026-10-10 14:56–14:57 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy b73dea7b2eda0ae939592d6d762c73b7a33a92ae` 部署，脚本末行 `Deployed: b73dea7b2eda as v10.20.9`。实测公网深健康：`appVersion=10.20.9`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 17.5%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-10 实测主机定时器：`pwe-backup-db.timer` 上一次 2026-10-10 03:15 AEDT，下一次 2026-10-11 03:19 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-10，v10.20.9）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 17.1%、公网 17.1%，同一台主机 |
| 服务 FAQ | 有「Oceania region, which is wider than Australia」；没有「not pinned it to Australia」 |
| 隐私政策（英文、中文） | 有「in its Oceania region」和「or is required by law to keep」；中文页有对应两句 |
| 公开地址 | `/studio`、`/pricing`、`/manual/`、服务条款、`/lets-paint-showcase` 都是 200 |
| 窗口 | `/studio` 仍有 1 处加载脚本 |
| Assist 知识与 Worker | `version.json` 的 `commit` 是 `10.20.9-c955c8b6`；`/v1/assist/health?site=pwe-studio` 的 `knowledge` 相同（部署后约一分钟读的） |

### 这次不声称的

- **加密备份副本在大洋洲区域，依据是 Lee 2026-10-10 的话，不是本仓库量到的。** 主机上 rclone 的 `region` 写的是 `auto`，看不出位置。
- **已通知已订阅的工作室，依据同样是 Lee 2026-10-10 的话。** 通知的内容和日期本仓库没有记录。
- **Anthropic 删除期的第二个例外，依据是 pwe-ai-bots 与 paradise-production 两个会话读 Anthropic 隐私中心的结果。** 本仓库没有自己去读原文。
- **没有跑带登录的浏览器矩阵。** 这一版只改两页文字。
- **pwe-clinic 没有改。** 这一版不涉及安全、RLS、计费、Xero 或账务代码。它的文档是否还写着 AWS，没有打开核对。

## 更早一版四层身份（v10.20.8，2026-10-10 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；发布（含第 8 步部署）和放开窗口由 Lee 在会话里授权（2026-10-10「5 可以发版本 6 窗口可以开了」）。
> 轮次文件：`docs/handoff/claude/2026-10-10-assist-followups.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `40ba01bdb3d42c43856505e82d3701ac753baf39`，已在 `origin/main`。进运行时的改动只有一处：`ASSIST_WIDGET_MODE` 从 `gate` 改为 `on`，PWE Assist 的窗口对 product site 的所有访客出现。**零迁移**。local gate `All checks passed`，pytest 2575 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38021504308）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.8.tar.gz`，SHA-256 `d23d7bcc73f39d1e967f91e54a5c5d19c25c0bd6532c1690cab542202dd9c654`，`BUILD_INFO` commit `40ba01b…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.8.tar.gz`，SHA-256 `89dbd2be490ea58d2bf1e12ee5c3437fa8f9b162edb40dbd4edb75664f3aa833`，`BUILD_INFO` commit `40ba01b…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。Edition 不加载窗口脚本。 |
| Production | `pwestudio.online` = **v10.20.8**（Oracle ARM `pwe-arm`，commit `40ba01b`）。2026-10-10 14:44–14:45 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy 40ba01bdb3d42c43856505e82d3701ac753baf39` 部署，脚本末行 `Deployed: 40ba01bdb3d4 as v10.20.8`。实测公网深健康：`appVersion=10.20.8`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 17.1%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-10 实测主机定时器：`pwe-backup-db.timer` 上一次 2026-10-10 03:15 AEDT，下一次 2026-10-11 03:19 AEDT；`pwe-backup-full.timer` 上一次 2026-10-01，下一次 2026-11-01。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-10，v10.20.8）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 16.7%、公网 16.7%，同一台主机 |
| 窗口脚本在该在的页面上 | `/studio`、`/zh/studio/`、`/pricing`、`/zh/pricing`、`/manual/`、`/zh/manual/`、服务 FAQ、中文隐私政策、版本记录：各有 1 处加载脚本，没有 `?assist=1` 的条件 |
| 窗口脚本不在不该在的页面上 | `/lets-paint-showcase`、`/lets-paint-showcase/register`、`/platform-admin`、`/studio-admin`：0 处 |
| 发出的页面里没有写作标记 | 上面九个地址的 `data-lang=` 都是 0 处 |
| 浏览器，普通访客 | 清掉试用标记后打开 `/zh/pricing`（不带 `?assist=1`）：右下角是「问一句」，`data-site="pwe-studio"`、`data-lang="zh"` |
| Assist 知识与 Worker | `version.json` 的 `commit` 是 `10.20.8-3e4d49e8`；`/v1/assist/health?site=pwe-studio` 的 `knowledge` 相同 |

### 这次不声称的

- **没有跑带登录的浏览器矩阵。** 这两版没有改任何登录后的界面。
- **没有提交过一条真留言。** 表单只用陷阱字段验过：接口返回 201，不存、不发邮件。真留言是否入库、通知邮件是否发出，由 pwe-ai-bots 一侧看。
- **窗口只在桌面宽度的浏览器里看过。** 手机宽度下窗口的样子没有看。
- **加密备份副本存在哪个地区，没有核实。** Lee 2026-10-10 说不确定。页面写的是「没有限定在澳大利亚境内」。
- **旧的 AWS 实例上已没有客户数据，这一条没有核实。** Lee 2026-10-10 说数据已清理。页面没有写这句话。2026-10-10 实测那台主机的 80 端口仍返回 301。
- **隐私政策第十节没有照 Lee 的一句原话写。** Lee 说「最终数据还是在 oracle 那边」。助手的对话和留言实际保存在 Cloudflare 的数据库里（pwe-ai-bots 的 `wrangler.jsonc`，`--location oc`），不在 Oracle 主机上。页面写的是事实：记录由我们保存、不由 Anthropic 保存、在 Cloudflare；工作室自己的记录在墨尔本的主机上，不会发给助手。已在汇报里告诉 Lee。
- **没有通知已订阅的工作室。** 隐私政策第十一节写着：实质影响信息处理方式的变更，会在生效前书面告知。数据所在地 2026-09-17 就变了。（Lee 2026-10-10 稍后答复：他已经通知了。）
- **浏览器控制台仍有一条旧报错。** Cloudflare 注入的 `beacon.min.js` 被本应用的 CSP 拦下。不是这两版引入的，没有处理。
- **pwe-clinic 没有改。** 这两版不涉及安全、RLS、计费、Xero 或账务代码。它的文档是否也写着 AWS，没有打开核对。

## 更早一版四层身份（v10.20.7，2026-10-10 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填。
> 操作者：Claude 会话执行第 1–9 步；发布由 Lee 在会话里授权（2026-10-10）。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `dd6610e98b70ef231bf5199ed19a8b33bb7991df`，已在 `origin/main`。进运行时的改动：`4a5ddd3` 四个公开页面的主机位置改为 Oracle Cloud 墨尔本；`80c3126` 首页表单提交到询盘接口、窗口脚本（`gate` 档）、隐私政策第十节；`59bf538` 定价页用词和 Assist 知识的清理。**零迁移**。local gate `All checks passed`，pytest 2575 passed / 41 skipped，租户隔离 257 / 0；CI gate 在同一提交上通过（run 38021032455）。 |
| Package / SaaS | `PWE-StudioSaaS-aws-10.20.7.tar.gz`，SHA-256 `cbdbd0acd5face4125efbdd9721d7f52ba085e34238d5d854384ff7660a1813a`，`BUILD_INFO` commit `dd6610e…`。 |
| Package / Edition | `PWE-Studio-Edition-10.20.7.tar.gz`，SHA-256 `e8ef2c43884eb5ea5e975950b55cf7652d60491183ff21b8a9b1705662721e08`，`BUILD_INFO` commit `dd6610e…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等。 |
| Production | `pwestudio.online` = **v10.20.7**，2026-10-10 14:36–14:37 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy dd6610e98b70ef231bf5199ed19a8b33bb7991df` 部署，脚本末行 `Deployed: dd6610e98b70 as v10.20.7`。实测公网深健康：`appVersion=10.20.7`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-10 实测主机定时器：`pwe-backup-db.timer` 上一次 2026-10-10 03:15 AEDT，下一次 2026-10-11 03:19 AEDT。 |

### 部署后验收（生产实测，2026-10-10，v10.20.7）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 16.3%、公网 16.3%，同一台主机 |
| 18 个公开地址 | 全部 200 |
| 主机位置 | `/studio`、服务 FAQ、隐私政策、服务条款都写着墨尔本；`ap-southeast-2` 和 `Lightsail` 出现 0 次 |
| 定价页 | 写的是「a full set of sample data」 |
| Assist 知识 | 四个地址 200；`commit` 是 `10.20.7-94d60592`，`index.json` 与之相同；两种语言的 `sha` 与正文相符；有墨尔本，没有悉尼区域、计算器控件、`coreOne`、「真数据」 |
| Worker 手里的 Assist 知识 | `/v1/assist/health?site=pwe-studio` 的 `knowledge` 是 `10.20.7-94d60592`，部署后一分钟内已跟上 |
| 窗口（`gate` 档） | 浏览器带 `?assist=1` 打开 `/studio`：右下角出现「Ask」；点开后点起手问题「Where is our data kept?」，回答是墨尔本、Oracle Cloud、加密的异地备份及其两处不足，出处是 Service FAQ 和 Pricing |
| 表单 | 浏览器里填合成内容并设上陷阱字段后发送：`POST /v1/assist/enquiries` 返回 201，页面换成成功态。陷阱字段有值时接口不存、不发邮件 |

## 上一版四层身份（v10.20.6，2026-10-10 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；发布（含第 8 步部署）由 Lee 在会话里授权（2026-10-09「1. 发布 2. 提交 推送 同步 3. 加入 执行」）。
> 轮次文件：`docs/handoff/claude/2026-10-09-assist-knowledge.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `d0020083f6aaa5cffdc03cf8b677788a943a2557`，已在 `origin/main`。进运行时的改动：`f68a66e` 新增 `/studio/assist/` 下四个只读地址，发布 Assist 知识；新模块 `backend/studiosaas/services/assist_knowledge.py`。**零迁移**。不动安全、RLS、计费逻辑、Xero、账务代码。不读租户数据。local gate `All checks passed`，pytest 2532 passed / 41 skipped，租户隔离 257 passed / 0 failed；CI gate 在同一提交上通过（run 37933999479）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.6.tar.gz`，SHA-256 `cc7f7f8462ae8f78c34ba40154572a4746ae95d77b48772f8f71f7cb46aa3a18`，`BUILD_INFO` commit `d002008…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.6.tar.gz`，SHA-256 `bc66afd158e1ec61c51c9f846eff8f57f95eaaf5e19775d967b2e3f36e1f49ea`，`BUILD_INFO` commit `d002008…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。两个包在仓库外的 worktree 里构建，随后移到主检出的 `dist/`。 |
| Production | `pwestudio.online` = **v10.20.6**（Oracle ARM `pwe-arm`，commit `d002008`，镜像 `studiosaas:10.20.6`）。2026-10-10 00:04–00:05 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy d0020083f6aaa5cffdc03cf8b677788a943a2557` 部署，脚本末行 `Deployed: d0020083f6aa as v10.20.6`。实测公网 `/v1/health?deep=1`：`appVersion=10.20.6`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 15.9%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-10 实测主机 `/var/log/pwe-backup.status`：`db` 最近四次（10-06 至 10-09 约 03:15 AEDT）都是 `exit=0`；下一次定时 2026-10-10 03:15 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-10）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 15.5%、公网 15.5%，同一台主机 |
| 四个 Assist 知识地址 | `/studio/assist/version.json`、`index.json`、`knowledge.en.txt`、`knowledge.zh.txt` 都是 200 |
| 四份文档互相一致 | `index.json` 的 `commit` 等于 `version.json` 的（`10.20.6-8f138d7c`）；两种语言的 `sha` 都等于各自文字的 SHA-256 前 12 位 |
| 套餐数字 | Assist 知识里是 49 / 99 / 189，学员上限 50 / 250 / 500，与同一时刻的 `/pricing.md` 相同；`numbers` 里有 189、没有 199 |
| 披露句 | 两种语言各一句，取自首页原文 |
| 缓存头（经 Cloudflare） | `version.json` 是 `no-store`；`?v=` 等于当前 `commit` 或 `sha` 时是 `immutable`；其余是 `no-store`。四个地址都带 `X-Robots-Tag: noindex` |
| 原有公开地址 | `/`、`/studio`、`/zh/studio/`、`/pricing`、`/zh/pricing`、`/manual/`、`/zh/manual/`、服务 FAQ、版本记录、`/studio/llms.txt`、`/pricing.md`、`/sitemap.xml`、`/lets-paint-showcase`、`/v1/public/plans` 都是 200 |
| 浏览器里打开 `/pricing` 和 `/zh/studio/` | 三张套餐卡是 $49 / $99 / $189，主推徽标在 Studio plan 上；首页披露句在；没有坏图 |
| 版本记录页 | v10.20.6 的条目已在线上 |
| 主机上的容器 | `pwestudio-app-1` 镜像 `studiosaas:10.20.6`，`healthy` |

### 这次不声称的

- **没有跑带登录的浏览器矩阵。** 这一版没有改任何登录后的界面。验收只覆盖公开地址。
- **正式环境的 Worker 还没有读过这四个地址。** pwe-ai-bots 的会话 2026-10-10 报告：预备环境的 Worker 临时指向线上，三类地址都读到了。这一条不是本仓库实测的。本仓库 2026-10-10 实测：`curl` 默认的客户端标识得到 200；Python `urllib` 默认的客户端标识得到 403（Cloudflare 拒绝）。
- **Assist 知识里有版本号。** 手册和 FAQ 页面上印着 `v10.20.6`。所以每次发布之后两种语言的 `sha` 都会变，即使正文没有改。
- **浏览器控制台有一条不是本版引入的报错。** Cloudflare 注入的 `beacon.min.js` 被本应用的 CSP 拦下。本版没有改 CSP，也没有处理这一条。
- **没有在真正的 Edition 里验证四个地址是 404。** 只有测试。
- **pwe-clinic 没有改。** 这一版不涉及安全、RLS、计费、Xero 或账务代码，不需要同样的改动。

## 上一版四层身份（v10.20.5，2026-10-09 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；第 8 步部署由 Lee 在会话里授权（2026-10-09「按照你的推荐 执行 同步 推送 部署」）。
> 轮次文件：`docs/handoff/claude/2026-10-09-english-coverage-and-noun-rulings.md`「第三批」一节。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `d5d2b914e6368c013012251ee02f37e5acbec3c6`，已在 `origin/main`。进运行时的改动都是文字和截图：`7c56d6b` 英文第三批；`44ea0f5` 重拍 8 张手册截图。**零迁移**，不动安全、RLS、计费逻辑、Xero、账务代码。local gate `All checks passed`，pytest 2558 passed / 41 skipped；CI gate 在同一提交上通过（run 37919754311）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.5.tar.gz`，SHA-256 `fa486954062629af02bd7803565abe12c6b4f60391766fec0bec2def9156432f`，`BUILD_INFO` commit `d5d2b91…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.5.tar.gz`，SHA-256 `39089c21e9d05a14c0e0ef70422f6e27b8e167e5bb2764d04a4806a76906950c`，`BUILD_INFO` commit `d5d2b91…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Production | `pwestudio.online` = **v10.20.5**（Oracle ARM `pwe-arm`，commit `d5d2b91`，镜像 `studiosaas:10.20.5`）。2026-10-09 由 `bash deploy/oracle/pwestudio_arm.sh deploy d5d2b914e6368c013012251ee02f37e5acbec3c6` 部署，脚本末行 `Deployed: d5d2b914e636 as v10.20.5`。实测公网深健康：`appVersion=10.20.5`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 15.3%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-09 实测主机 `/var/log/pwe-backup.status`：`db` 最近一次 2026-10-09 03:17 AEDT，`exit=0`；下一次定时 2026-10-10 03:15 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-09）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 14.9%、公网 14.9%，同一台主机 |
| 浏览器矩阵 | 642 条断言、0 失败、21/22 页。`cms_roster_teacher` 仍跳过：直连 403，浏览器登录 401 |
| CMS 13 个视图，英文（owner，`lets-paint-showcase`，只读） | `<html lang>` = `en`，页面脚本错误 0。剩下的中文都是租户自己录入的课程名、课包名、家庭名、跟进备注。操作日志页那一句现在是英文 |
| 设置页 6 个分区，英文（只读，按地址打开） | `team`、`operational`、`maintenance`、`integrations`、`workspace`、`billing-identity` 都没有中文 |
| 公开地址 | `/`、`/studio`、`/zh/studio/`、`/manual/`、两个租户的页面、新截图 `05-portfolio.en.webp` 都是 200 |

### 这次不声称的

- **生产上没有点任何控件。** 排课页月份标题、学员档案的 `Portfolio` 标题、含「的作品」的备注原样显示，这三处只在本机和测试里验过。
- **手册里三组排课截图的周五显示 3 人，不是原演示数据的「—」。** 原因在本会话：本机点击走查点了「Add to roster」，这个按钮直接加人。只影响本机的合成数据和截图里的一个数字。
- **CMS 验收只看了 owner 角色**，没有看手机宽度。
- **pwe-clinic 没有改，也没有打开核对。**

## 上一版四层身份（v10.20.4，2026-10-09 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；第 8 步部署由 Lee 在会话里授权（2026-10-09「按照推荐 提交 推送 部署 英文再做一轮」）。
> 轮次文件：`docs/handoff/claude/2026-10-09-english-coverage-and-noun-rulings.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `411f78b90e5c75286d8e1674875951c5adc1eca8`，已在 `origin/main`。进运行时的改动都是文字和截图：`2551815` 公开页用 `%WORK%`、`Insights` 改 `Analytics`；`8994506`、`2e5deab` CMS 英文词条与拼接句；`ca9ab7f` 手册 48 张截图重拍。**零迁移**，不动安全、RLS、计费逻辑、Xero、账务代码。local gate `All checks passed`，pytest 2554 passed / 41 skipped；CI gate 在同一提交上通过（run 37904495411）。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.4.tar.gz`，SHA-256 `ed419b232d226045602034cf55493dcf1efe0d1a976719049c3e8da0c6c0bcc9`，`BUILD_INFO` commit `411f78b…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.4.tar.gz`，SHA-256 `e2d326c78d47717b2fbb78ff4282eb20038c51e84c0077e64d38956b53cab127`，`BUILD_INFO` commit `411f78b…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。这次在主 checkout 里打包，工作树干净。 |
| Production | `pwestudio.online` = **v10.20.4**（Oracle ARM `pwe-arm`，commit `411f78b`，镜像 `studiosaas:10.20.4`）。2026-10-09 由 `bash deploy/oracle/pwestudio_arm.sh deploy 411f78b90e5c75286d8e1674875951c5adc1eca8` 部署，脚本末行 `Deployed: 411f78b90e5c as v10.20.4`。实测公网深健康：`appVersion=10.20.4`、`db=ok`、`mode=saas`、5 个租户、`workspaces.stale=0`、`themes.unreadable=0`、磁盘 14.9%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-09 实测主机 `/var/log/pwe-backup.status`：`db` 最近四次（10-06 至 10-09，约 03:15 AEDT）都是 `exit=0`；下一次定时 2026-10-10 03:15 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-09）

| 验的东西 | 结果 |
|---|---|
| 浏览器矩阵 | 642 条断言、0 失败、21/22 页。`cms_roster_teacher` 仍跳过：直连 403，浏览器登录 401 |
| CMS 13 个视图，英文（owner，`lets-paint-showcase`，只读） | `<html lang>` = `en`，页面脚本错误 0。11 个视图里剩下的中文都是租户自己录入的课程名、课包名、家庭名、跟进备注 |
| 上一行的例外 | 操作日志页有一句仍是中文：「只载入了最近 200 条服务端操作记录。…」。它在源码里跨两行，两道覆盖检查都不看跨行的 JSX 文字 |
| 公开页，`music-studio-showcase`，中英文 | 展示页、报名页、首页都没有「作品」，没有露出 `%WORK%`；英文展示页 `6 published pieces`；同意条款写 `the student's pieces` |
| 公开页，`lets-paint-showcase`，中英文 | 展示页 `共 13 项` / `13 published works`；同意条款仍写「学员作品」；没有露出 `%WORK%`；页面脚本错误 0 |
| 公开地址 | `/`、`/studio`、`/zh/studio/`、`/pricing`、`/manual/`、`/zh/manual/`、两个租户的首页、展示页、报名页、两张新截图都是 200；`/nope` 带 `Sec-Fetch-Dest: document` 是 404 `text/html` |

### 这次不声称的

- **英文覆盖没有做完。** 跨行的 JSX 文字、`name + '…'` 拼接、只有点开才出现的界面都没有进检查。生产上已见到一句（上表）。
- **生产上没有点开任何弹窗。** 充值确认框的英文只在本机点出来看过；生产验收全程只读。
- **CMS 验收只看了 owner 角色**，没有看手机宽度。
- **pwe-clinic 没有改，也没有打开核对。**

## 上一版四层身份（v10.20.3，2026-10-09 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Claude 会话执行第 1–9 步；第 8 步部署由 Lee 在会话里授权（「提交 推送 部署 更新文档」）。
> 轮次文件：`docs/handoff/claude/2026-10-09-v10.20.3-topup-english.md`。

| 层 | 精确事实 |
|---|---|
| Source | 部署的是 `3a7b36ab0bbe781c15388862b87eb4b54bd8c736`，已在 `origin/main`。进运行时的改动都是界面文案：`fdc488a`、`d21927d` 两本字典改用术语表的词（课包、课时、官网）；`3a7b36a` 给充值页补 22 条英文词条和 2 条单复数规则，改两句夹英文的中文，重拍 `04-topup` 手册截图。**零迁移**，schema 仍至 `0047_xero_transport.sql`。安全、RLS、计费逻辑、Xero、账务代码没有改。2026-10-09 本机 local gate `All checks passed`，pytest `2527 passed, 41 skipped`；CI gate 在 `3a7b36a` 上通过。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.3.tar.gz`，SHA-256 `fbd6efb82405583c99c542cdd4cffbbe1c552e7cb82d6e3eb9ba467b34f91594`，`BUILD_INFO` commit `3a7b36a…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.3.tar.gz`，SHA-256 `78765613ed49b6a85b1b935707506b9984948272b4faccfb5a089acc5b193987`，`BUILD_INFO` commit `3a7b36a…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。两个包在一个临时的干净 worktree 里构建，原因见下面「这次不声称的」。 |
| Production | `pwestudio.online` = **v10.20.3**（Oracle ARM `pwe-arm`，commit `3a7b36a`，镜像 `studiosaas:10.20.3`）。2026-10-09 由 `bash deploy/oracle/pwestudio_arm.sh deploy 3a7b36ab0bbe781c15388862b87eb4b54bd8c736` 部署，脚本末行 `Deployed: 3a7b36ab0bbe as v10.20.3`。实测公网 `/v1/health?deep=1`：`appVersion=10.20.3`、`db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 14.5%。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。2026-10-09 实测主机 `/var/log/pwe-backup.status`：`pwe-backup@db` 最近三次（10-07、10-08、10-09 约 03:15 AEDT）都是 `exit=0`；下一次定时 2026-10-10 03:15 AEDT。部署脚本本身不做部署前备份。 |

### 部署后验收（生产实测，2026-10-09）

| 验的东西 | 结果 |
|---|---|
| 部署前的目标守卫 | `pwe-arm` 磁盘 14.1%、公网 14.1%，同一台主机 |
| 浏览器矩阵 | 642 条断言、0 失败、21/22 页。`cms_roster_teacher` 仍跳过：直连 403，浏览器登录 401 |
| 充值页，中文（owner，`lets-paint-showcase`） | `<html lang>` = `zh-CN`；看到 `课包管理`、`添加课包`、`课包快选`、`确认退款退课`；没有 `套餐`、`门户网站`；页面脚本错误 0 |
| 充值页，英文 | `<html lang>` = `en`；除租户自己起的课包名外没有中文；看到 `Credit packs`、`Add credit pack`、`Confirm refund`、`User manual`、`1 credit`；没有 `1 credits` |
| 公开地址 | `/`、`/studio`、`/zh/studio/`、`/pricing`、`/manual/`、`/zh/manual/`、`/lets-paint-showcase`、`/assets/manual/04-topup.zh.webp` 都是 200；`/nope` 带 `Sec-Fetch-Dest: document` 是 404 `text/html` |

### 这次不声称的

- **其它 CMS 面板的英文没有补。** 上界 579 句，没有逐句核实。决定见「等 Lee」。
- **打包不是在主 checkout 里做的。** `build_aws_bundle.sh` 要求工作树干净，而主 checkout 里有另一个会话没提交的 `.gitignore` 和 `AGENTS.md`。本会话没有提交也没有 stash 它们，改在临时 worktree 里对同一个提交打包。那两个文件到本次 evidence closure 时仍未提交。
- **充值页的验收只看了 owner 角色。** manager、front_desk 没有单独看。
- **pwe-clinic 没有改。** 它的充值页很可能有同样的英文缺口（not verified：没有打开 Clinic 核对）。

## 上一版四层身份（v10.20.2，2026-10-08 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 操作者：Lee 执行部署；Claude 会话准备发布并做部署后验收。
> 轮次文件：`docs/handoff/claude/2026-10-08-v10.20.2-cms-dictionary.md`。

| 层 | 精确事实 / 预期 |
|---|---|
| Source | 部署的是 `dc15be419ac15433f17e640946e68a64ee265221`，已在 `origin/main`（由 `release/10.20.2` 快进）。进运行时的改动两处：`924ab01` 补回 `cms-i18n.js` 的逗号，CMS 的英文模式与语言切换恢复（自 v10.16.0 起失效，生产 v10.20.1 也是）；`d75c150` 让上传文件名守卫拒绝 `..`。其余为测试、CI 与文档：`a83bec4` 执行两份词典的回归测试；`d75c150` 让 CI gate 在 werkzeug 3.1.9 下转绿；`1c562d0` / `a03cfa4` STE-lite v1 写作规则。**零迁移**，schema 仍至 `0047_xero_transport.sql`。local gate（2026-10-08，`TEST_PORT=8775`，werkzeug 3.1.8）：`All checks passed`，pytest `2465 passed, 41 skipped`，legacy smoke 73/0，租户隔离 `257 passed, 0 failed`。CI gate（werkzeug 3.1.9）：分支 run `37626677383`、main run `37627048320` 均 success。本 closure 提交只改文档，不在已部署的包里。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.2.tar.gz`，SHA-256 `76aef2917caa54bab201d65367045ef2a94f6c7e9e7c292075e5f6a9874a229b`，`BUILD_INFO` commit `dc15be4…`。Oracle 路径不消费它，作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.2.tar.gz`，SHA-256 `26cc543463b4aa8049130b66a841cd8679f7e3b3d9be347ca9316a69fa28c426`，`BUILD_INFO` commit `dc15be4…`。两个包通过 `verify_release_bundles.sh`；三方提交守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Production | `pwestudio.online` = **v10.20.2**（Oracle ARM `pwe-arm` / `130.162.197.219`，commit `dc15be4`，镜像 `studiosaas:10.20.2`）。2026-10-08 约 00:30 AEDT 由 `bash deploy/oracle/pwestudio_arm.sh deploy dc15be419ac15433f17e640946e68a64ee265221` 部署，脚本输出 `Deployed: dc15be419ac1 as v10.20.2`。实测公网 `/v1/health?deep=1`：`appVersion=10.20.2`、`db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 14.0%（123.97 GB 空闲）；主机内部 deep health 同为 10.20.2。回滚命令：`bash deploy/oracle/pwestudio_arm.sh deploy 147458b14ee7579eb9eacdfa9548af729341778b`。 |
| Backup / migration | **本版零迁移**，未设 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR`。异地备份由主机上的 `pwe-backup@db` / `pwe-backup@full` timer 负责（not verified 2026-10-08：本轮未上主机查最近一次运行）。 |

### 部署后验收（生产实测，2026-10-08）

| 验的东西 | 结果 |
|---|---|
| 版本身份 | 公网与主机内部 deep health 都报 `10.20.2`；`pwestudio_arm.sh status`：`STUDIOSAAS_VERSION=10.20.2`，app commit `dc15be4…`，`pwestudio-app-1` healthy |
| 公开面 | `/` 200；`/platform-admin` 200；`/register` 404（仍须 404）；http → 308 https；https 200，TLS 校验通过，HTTP/2 |
| 本版主修复：CMS 词典 | `/lets-paint-showcase/cms` 200，引用 `cms-i18n.js?v=10.20.2&h=a146b86d0717b603`。线上该文件 71,339 字节，在 node vm 里执行：加载不抛错，`StudioI18n.mount` 调用 1 次；第 739 行已带逗号 |

### 这次收口不声称的

- **没有在浏览器里实际切换 CMS 语言。** 证据是线上词典在 node vm 里能加载并调用 `mount`，不是一次真人登录后的中英切换。
- **浏览器矩阵本版没有跑。**
- 生产镜像仍按 `deploy/aws/requirements.lock` 装 werkzeug 3.1.8；`requirements.txt` 的 `>=3.1.8,<3.2` 只约束开发与 CI。
- 备份 timer 的最近一次运行未核实（见上表）。

## 上一版四层身份（v10.20.1，2026-09-17 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 轮次文件：`docs/handoff/claude/2026-09-17-oracle-deploy-path.md`。

| 层 | 精确事实 / 预期 |
|---|---|
| Source | 部署的是 `147458b14ee7579eb9eacdfa9548af729341778b`。`main` 领先于它，是有意的：`147458b` 之后的每个提交都只改发布工具、测试或文档（`87896ec` 修矩阵登录、`2026-09-17-post-migration-tidy.md` 那一轮让 `release.sh` 指向 Oracle），没有一个进运行时，为它们重启生产没有道理。核对方法是 `git diff --stat 147458b origin/main`——在这里写一个数字，下一个提交就让它变错。内容：**生产在 2026-09-17 迁到 Oracle ARM**（Cloudflare 橙云 + Caddy）之后，仓库里没有任何一条通往它的脚本路径——runbook 里是散文，而 `deploy/aws/pwestudio_remote.sh` 默认指向仍在运行的旧 Lightsail 机。本版补上：`deploy/oracle/pwestudio_arm.sh`（status / verify-target / health / logs / deploy / ssh），带与 AWS 路径同样的两道守卫；两条路径都加了「上传前证明目标机就是公开地址所指的那台」与「部署后断言公开边缘报出刚构建的版本」。文档层把 runbook、README、Deployment、Roadmap、deploy/aws 的说明全部对齐到新拓扑，并保留带日期的历史记录不动。README 的三行状态表此前**全错**（sed 盲替所致），已改写并补上守卫。**零迁移**，schema 仍至 `0047_xero_transport.sql`；**零运行时代码改动**。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.1.tar.gz`，SHA-256 `c36b8a19c93baea37377fdd6b89133b3fc4d38c9b191f11ced3719a5ce6fcf37`。Oracle 路径不消费它（镜像在机器上从 commit 构建），保留作归档。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.1.tar.gz`，SHA-256 `6a23d84a0e53ca118b7db7166ff2c629a3fb551748357904617218226375b2d3`。两个包通过 `verify_release_bundles.sh`。 |
| Production | `pwestudio.online` = **v10.20.1**（Oracle ARM，commit `147458b`）。实测 `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 7.6%。部署走 `deploy/oracle/pwestudio_arm.sh deploy 147458b`。 |
| Backup / migration | **本版零迁移。** 新主机的备份是 systemd timer 驱动的**加密异地备份到 Cloudflare R2**（`pwe-backup@db` / `pwe-backup@full`），比旧主机「同机 cron」的安排好——那一条正是 2026-08-16 体检点名的「不能叫灾备」。当天 18:32 / 18:33 各手工跑过一次，`exit=0`；下一次定时 2026-09-18 03:19。 |

### 部署后验收（生产实测，2026-09-17）

| 验的东西 | 结果 |
|---|---|
| 浏览器矩阵 | **642 条断言、0 失败、21/22 页**。唯一跳过的 `cms_roster_teacher` 现在**被诊断出来而不是被掩盖**：直连 403（边缘），换浏览器登录 401 —— teacher 账号的口令确实不是共享的演示口令。此前两种不同的失败报的是同一句话 |
| 公开面 | `/`、`/studio`、`/zh/studio/`、`/pricing`、`/manual/`、`/lets-paint-showcase`、`/customer-resources/Release_Notes.html` 全 200；`/nope` + `Sec-Fetch-Dest: document` → 404 `text/html` |
| 部署路径本身 | 第一次真跑**失败**（compose 少 `--profile local-db`），生产全程未受影响：容器 uptime 没断、公开仍报 v10.20.0。修好后重跑成功 |
| 守卫（两个方向） | `pwestudio_remote.sh verify-target` **拒绝**（旧机证不出服务该域名）；`pwestudio_arm.sh verify-target` 通过（两侧磁盘 6.5%，同一台） |

### 这次收口不声称的

- **（同日后续轮次已把下面这条从散文变成拒绝：范围内动了 `backend/db/migrations/` 的部署，
  不带 `PWESTUDIO_ARM_BACKUP_TAKEN_FOR=<完整 commit>` 就不放行。备份本身仍要人在机器上做。）**
- **`deploy/oracle/pwestudio_arm.sh` 不做部署前备份。** 旧的 AWS 路径在切换前会跑一次
  `lightsail_ctl.sh backup`；新脚本没有对应动作。本版零迁移，没有任何数据处于风险中，
  但**带迁移的版本不能就这样发**。异地备份由 systemd timer 覆盖，那是定时的，不是
  部署触发的。
- **生产运行的不是 `main` 的头。** `main` 领先的提交都只改本机工具、测试与文档。为不进运行时的
  改动重启生产没有道理；这一行就是记录它。
- **Cloudflare 的 bot 检查会挡住任何非浏览器客户端。** 本版把矩阵的登录改成走真实
  浏览器；其它以 `urllib` 打生产的脚本还没查过。（同日后续轮次查过：另有三个脚本用
  `urllib`，全部默认打本机，发布路径上没有第二个。）
- `cms_roster_teacher` 一页仍未检查（teacher 口令未提供）。

## 上一版四层身份（v10.20.0，2026-09-12 · 已发布；2026-09-17 随迁移在 Oracle 上重建）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 轮次文件：`docs/handoff/claude/2026-09-12-back-office-hierarchy.md`。

| 层 | 精确事实 / 预期 |
|---|---|
| Source | 提交 `e5140571725671a3e08c4ddb9c8accac36eef99f`，已在 `origin/main`。内容：后台三个面的层级整理，按 `jobs-simple-design` + `apple-design` 走查后实测下刀 —— 学员档案的响控件 14 → 2（十二个行内写操作降级，页面只留 `新建` 一个实心）；课程安排保留十个行内签到（那是任务本身）而把更危险的批量签到降级；平台控制台的 `Refresh` 从 `btn-primary` 降为 secondary（此前四个最响的控件全是 chrome）；工作台同一个变量渲染三次改为一次（`todayEffectiveCount` 4→1、`totalStudents` 3→1）；每行都有的 `待上课` 徽章与同名 pill 下的订阅状态都改为「只在非默认态出现」；CMS 侧栏写死的绿色「已连接」删除（顶栏那个才是接状态的）；41 处 11px 以下字号归零；课时徽章补可访问名。另修客户发布说明在手机上整页横向溢出（`1fr` 丢了 `minmax(0,…)`）与 v10.19.0 发出的重复 charset。**零迁移**，schema 仍至 `0047_xero_transport.sql`。本机 `verify_local.sh` **All checks passed**，pytest `2489 passed, 41 skipped`。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.20.0.tar.gz`，SHA-256 `6e3bd5519e03fc77b502d6a4bcd387adc4b8516c0233feba2ca2cbac5fbe619f`。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.20.0.tar.gz`，SHA-256 `728aa97d3c76034693f7209df587165c4f8c1b39bb8580262acd1f1f8e040bc7`。三方守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Production | `pwestudio.online` = **v10.20.0**。2026-09-12 部署到 AWS Lightsail 时实测 `/v1/health?deep=1`：`db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 18.2%。**2026-09-17 生产迁到 Oracle ARM**（Cloudflare 橙云 + Caddy，`130.162.197.219`），同一个提交在 ARM 上重建；当天实测该版本三处独有改动在线上仍然成立，磁盘 6.2%。迁移方案与发布方式见 `docs/Release_Runbook.md` 的「Where production runs」。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260912T080929Z.dump` + 同名 manifest。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后验收（生产实测，2026-09-12）

| 验的东西 | 结果 |
|---|---|
| 浏览器矩阵 | **642 条断言、0 失败、21/22 页**（发布前同一套跑出 3 失败，全是发布说明的横向溢出）。`cms_roster_teacher` 因 teacher 口令未提供仍跳过 |
| 学员档案的实心控件 | **14 → 2**（`新建` 与当前筛选片）。十二个行内写操作已降级；测法是逐个控件算填色对页面底色的对比度 |
| 课程安排 | 13 → 12。十个行内签到**保留**（那是任务本身），降的是更危险的批量签到 |
| 客户发布说明 @375px | `scrollWidth 375 / viewport 375` —— 不再横向滚动（发布前 681） |
| 错误页响应头 | `text/html; charset=utf-8`，只有一个 charset |
| 平台控制台（Chrome 手工走查） | `refreshBtn` = `btn-secondary`；租户表五行里三行的 `active / active` 收成一行，两行 `onboarding / trialing` 保留两行 —— 正是「只在不同时才出现」 |

### 这次收口不声称的

- **平台控制台仍然不在自动矩阵里。** 它需要 platform-admin 凭据，矩阵的角色表里没有
  这一角色，而我不经手明文口令。本版对它的验证是**手工走查 + 源码级门禁**
  （`test_the_header_does_not_out_shout_the_page`、
  `test_the_subscription_status_is_not_printed_under_the_identical_pill`），
  不是自动化覆盖。要自动化，得先给矩阵一条从 0600 文件读平台管理员口令的路径。
- `cms_roster_teacher` 一页仍未检查。
- **只跑 pytest 不足以证明 CMS 改动生效**：本轮亲历一次 2489 条全绿而 `cms-app.jsx`
  编译失败（esbuild 报错后留着上一版 bundle）。`verify_local.sh` 的过期检查抓得住，
  已验证；但别用 pytest 的绿色替代它。

## 上一版四层身份（v10.19.0，2026-09-12 · 已发布、已部署）

> 第 6–9 步已执行，本表已由实测回填（runbook 第 9 步）。
> 轮次文件：`docs/handoff/claude/2026-09-12-brand-realignment-r1.md`。

| 层 | 精确事实 / 预期 |
|---|---|
| Source | 提交 `6f1b186a0950b763fe2cb5cc505dec7f26075648`，已在 `origin/main`；分支 `claude/ui-ux-pro-max-audit-073a82` 亦已推送。内容：品牌对齐变更单的 R1 —— 门禁先行（L1 从 0 页进入浏览器矩阵到 9 页；颜色字面量守卫与脚本语法检查覆盖门户；五个「不可能变红」的门禁改成能红），然后 P0 四条（租户站可能整片空白、三份法律文件的私人 Gmail、错误页是裸 JSON、询盘打开空邮件）、P1 七条（其中「警示色当文字」实测是 20 处而非 3 处，另有 6 处 hover 态）、L1 门户观感（主按钮改墨底纸字、琥珀只剩收尾带一处作地、买点补主按钮、标题字重与字距、手写月费、六条无效声明）、L2 租户站 + regenerate。**零迁移**，schema 仍至 `0047_xero_transport.sql`。本机 `verify_local.sh` **All checks passed**，pytest `2367 passed, 135 skipped`，租户隔离 `254 passed, 0 failed`。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.19.0.tar.gz`，SHA-256 `a93690e83ce4465301cd5d7e2b606a2975931b7764eea9d432c1b2db81318d86`。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.19.0.tar.gz`，SHA-256 `32bc94ad80f7f0464ca33d19404c67f9db5835dd261b9b9d031bcd8c0f71ff80`。 |
| Production | `pwestudio.online` = **v10.19.0**。2026-09-12 实测 `/v1/health?deep=1`：`db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.status=ok`、`themes.unreadable=0`、5 个租户、磁盘 18.0%。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260912T065503Z.dump` + 同名 manifest（实例 `/data/backups/postgres/`）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后验收（生产实测，2026-09-12）

| 验的东西 | 结果 |
|---|---|
| 错误页对浏览器出 HTML | `GET /nope` + `Sec-Fetch-Dest: document` → **404 `text/html`**；`GET /v1/nope` → 404 `application/json`。48 个出口共用 `api_error` 一处协商 |
| `/customer-resources/` | **301**（此前 404） |
| 租户站在脚本之后仍然可读 | `/lets-paint-showcase`：`<html class="js">`、28 个 `.reveal`、**24 个已可见**、`--glass-opacity` 解析为 `88%` |
| 全站琥珀作地只剩一处 | `/studio` 上遍历每个元素求 `backgroundColor === rgb(245,179,53)`，结果是 **`SECTION.band-amber` 一个**。此前是 5 处 |
| 主按钮 / 次按钮 / 标题 | 主 `rgb(14,23,41)` 底 `rgb(247,245,242)` 字；ghost 描边 `rgba(14,23,41,0.55)` = 3.90:1；h1 `600` / `-2.436px`（即 −0.018em @ 135px） |

### 这次收口不声称的

- **`/nope` 的响应头是 `text/html; charset=utf-8; charset=utf-8`** —— `Response(mimetype=…)`
  会自己追加 charset，而我把 charset 也写进了 mimetype。重复的参数被浏览器忽略，页面
  正常，但这是一处我发进生产的缺陷。下一轮第一件事改掉（用 `content_type=`）。
- **`ui_matrix.py` 仍然没有接进任何门禁**。本版补齐了它的覆盖面（13 → 22 页），
  接线留给单独一轮。
- **`cms_roster_teacher` 一页仍未检查**（teacher 账号密码未提供）。

## 上一版四层身份（v10.18.0，2026-09-11 · 已发布、已部署）

> **2026-09-12 由实测回填。** 本表此前把 v10.18.0 记成「源码候选，未发布 / 未推送 /
> 未构建」，Production 一行还写着 v10.17.0 —— 四处与事实不符：九步 runbook 在
> 2026-09-11 已经走完。这不是补一行记录：这张表是任何人（包括后来的会话）判断现状的
> 唯一文档，下一轮的四名独立核查里就有一名信了它，因而得出「v10.18.0 未部署」的
> 错误结论。**发布人执行完第 6–9 步就必须回写本表**，这是 runbook 第 9 步本身。

| 层 | 精确事实 |
|---|---|
| Source | 提交 `3fc745ea93635da489a17785e065fc1cf18edbf0`，已在 `origin/main`；`release/10.18.0-pwe-house` 亦已推送。内容：房子（PWE · 天域）接管根之前的四件事 —— 产品首页搬到 `/studio`（`/zh/studio/`），canonical / hreflang / og:url / sitemap / llms.txt 跟着走；`RESERVED_SLUGS` 26 → 49（房子的前缀 + 本应用一直路由却从未保留的根地址）；根 PWA manifest 的 `start_url` 不再是 `/`（`/platform-admin`、`/studio`），`sw.js` 升 `CACHE_VERSION`，租户 CMS 壳按租户盖 `manifest-cms.json`；`robots.txt` 加第二行 `Sitemap: …/sitemap-pwe.xml`；`/studio/llms.txt`；品牌文字改为「PWE · 天域 = 房子，PWE Studio = SaaS 产品线，Paradise Production · 天域影像 = 影像线」，租户页脚 `Powered by PWE`，产品站署名 `PWE · 天域出品` → `/`（只改文字，零图标）。改了 `tenant-template/`，3 个入库租户已本地重生成。**零迁移**，schema 仍至 `0047_xero_transport.sql`。本机门禁数字见 `docs/handoff/claude/2026-09-11-pwe-house.md`。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.18.0.tar.gz`（主 checkout，2026-09-11 14:28 AEST 构建），SHA-256 `a83b26497d420f65f28cfc09aaa664ef90963703ed8ee51b2fba68b9aa7e1914`。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.18.0.tar.gz`，SHA-256 `1f98c7895aa6782ee477fae5adc3923a6e39a66548f5b623f701cc44891d57bf`。 |
| Production | `pwestudio.online` = **v10.18.0**。2026-09-12 实测 `/v1/health?deep=1`：`db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.status=ok`、`themes.unreadable=0`、5 个租户、磁盘 17.4%（47.1 GB 空闲）。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260911T102700Z.dump` + 同名 manifest，在实例 `/data/backups/postgres/`（权限 `-rw-------`，与 03:15 那批 cron 产物的 `-rw-r-----` 可区分）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后验收（生产实测，2026-09-12 回填）

| 验的东西 | 结果 |
|---|---|
| STOP GATE 一：nginx 对 `/zh/` 是否精确匹配 | **通过。** `/zh/` `/zh/studio/` `/zh/pricing` `/zh/manual/` 全 200 —— 若配成前缀匹配，应用的全部中文页会 404 |
| STOP GATE 二：5 个生产租户 slug 是否撞上新保留名单 | **通过。** `lets-paint-showcase`、`lets-paint-studio` 均 200 |
| 新的规范地址 | `/studio` 200、`/zh/studio/` 200、`/studio/llms.txt` 200；`/` 与 `/zh/` 本版仍渲染首页（按设计，等 nginx 遮） |
| 其余公开面 | `/pricing` `/manual/` `/robots.txt` `/sitemap.xml` 全 200 |

### 这次回填顺带发现

- **`/customer-resources/` 本身是 404。** 它在 v10.18.0 里被加进 `RESERVED_SLUGS`，
  但路由只有 `@app.route('/customer-resources/<path:filename>')`（`server.py:1531`），
  Flask 的 `<path:…>` 不匹配空段，所以 `server.py:1547` 那条「目录 → Release_Notes」
  的 301 永远到不了。只有带文件名的地址能开。留给本轮 P0-03 一并处理。


## 上一版四层身份（v10.17.0，2026-09-07）

| 层 | 精确事实 |
|---|---|
| Source | v10.17.0 运行提交 `cb72f69f30252e700bb8567490310f46a29a6592` 已推送到 `main`。做的是 v10.16.0 附录 C 明写「留到下一轮」的四件事，其中两件的病因与记录不同，并顺出四个未记录的缺陷（三个在门禁自身）。本机 `verify_local.sh` **首次全绿**：`All checks passed`，pytest `2394 passed, 41 skipped`（v10.16.0 是 `2 failed, 2265 passed`）。**零迁移**，schema 仍至 `0047_xero_transport.sql`。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.17.0.tar.gz`，SHA-256 `46a880291bd43fca70bfb1ea68372ddf9d0a39b8ebcd78b6f238bc873ecccf74`；`BUILD_INFO commit=cb72f69f3025…`，mode=saas。三方守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.17.0.tar.gz`，SHA-256 `fa590f12b9e5befdcca3e191db6ee6ff2bc72fa38bacc6839c0364a111983886`；同一提交，mode=standalone。双包通过校验和、BUILD_INFO、入口、排除项与解包冒烟。 |
| Production | `pwestudio.online` = **v10.17.0**；deep health `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 16.7%。`http -> 301`、`https -> 200 proto=2`。**`GET /vendor/tailwindcss.js` 现在是 404**（此前 200、451,131 字节），`/assets/register-tailwind.css` = 16,943 字节。`ui_matrix.py --base https://pwestudio.online`：**416 条断言、0 失败、12/13 页**（`cms_roster_teacher` 因 teacher 账号密码未提供而跳过 —— 见下）。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260907T003855Z.dump` 及同名 manifest（deploy 自动产出）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后验收（生产实测，2026-09-07）

| 验的东西 | 结果 |
|---|---|
| 注册页外观是否变了 | **逐项相同。** 改动前在生产上取过基线（166 个元素 × 21 个计算属性，digest `ba8bf82f`）；部署后同一页面同一方法：`ba8bf82f`，`matchesPreReleaseBaseline: true`。脚本列表里 `tailwindcss.js` 已消失 |
| 451KB 编译器 | `GET /vendor/tailwindcss.js` → **404**；`/assets/register-tailwind.css` → 200，16,943 字节 |
| 侧栏状态文字对比度 | `text-green-600` **8.50**（发布前 2.75）、`text-red-600` **12.02**（3.74）、课程帮助卡 `text-amber-600` **11.87**（3.61）。对照：正文 7.41 未变；`bg-gray-800` 深色面 6.07，仍正确反转 |
| 悬空选择器 | `html[data-brand-scheme] :root` 规则数 **0**（此前 1，它会静默吞掉紧随其后的规则） |
| v10.16.0 的遮罩层修复是否还在 | `bg-black/50` → `color(srgb 0.129 0.106 0.098 / 0.5)`，仍生效 |
| 层叠里的 `!important` | 32 → **28** |
| 手机编辑区宽度断言 | **首次在生产上跑过**：375px 下 `.settings-panel` = 343px（needs ≥ 300px），`.workbench-layout` = 343px。v10.16.0 收口时明写「从没在生产上跑过」，这一条现在关掉了 |

### 这次收口不声称的

- **`cms_roster_teacher` 一页仍未检查**：生产 `teacher.showcase@pwe-studio.invalid` 的密码未提供，返回 401。矩阵会自己说出来（`12/13 pages checked, 1 skipped`），不再报成「0 失败」。
- **`~/.studiosaas/showcase-credentials.txt` 里的生产密码在本轮排查中被打印到了会话输出里**（脱敏正则只覆盖同行 `label: value`，而那个值单独占一行）。建议轮换该 demo 租户口令。生产专用凭据已另存为 `showcase-credentials.production.txt`（0600），矩阵通过 `STUDIOSAAS_DEMO_CREDENTIALS_FILE` 读它。
- **`!important` 还剩 46 行**（源码计数）。把阴影/圆角移进 Tailwind 主题实测会改 14 处圆角、让 2 个 `disabled` 按钮失去阴影；收窄 `[class*="text-…"]` 的子串匹配实测会让 46 个元素失去对比度补偿。两件都留给单独一轮。

### 本版做了什么

**四件记过的事**

| 附录 C 记的 | 实际是什么 |
|---|---|
| register.html 的 Tailwind 迁移 | 做了。它是最后一个加载 451KB 浏览器内编译器的页面，而且是**公开路由**（生产实测 `GET /vendor/tailwindcss.js` 451,131 字节）。换成 16,943 字节静态表，**166 个元素 × 21 个计算属性逐项相同**；vendored 编译器已从仓库删除，不再进任何发布包 |
| 51 行 `!important` 的清理 | 只有 9 条是「为压过 Tailwind」，其余 34 条是打印、减弱动效、安全区、iOS 缩放的必需品。本版删 5 条（每条 A/B 实测无差异），另 5 条移进主题的方案**实测会改 14 处圆角**，留下一轮 |
| 本机门禁缺口 | 病因不是测试，是 **gate 用超级用户跑应用侧检查**，而超级用户绕过 RLS。改成生产用的属主／应用双角色后全绿。顺带修三个「假绿」 |
| 生产 ui_matrix 凭据 | 已解决：**416 条断言、0 失败、12/13 页**。手机编辑区宽度断言**首次在生产上跑过**（`.settings-panel` 375px → 343px） |

**顺出来的六个**

1. **侧栏状态文字对比度 2.75:1。** `aside` 被列在「深色面」名单里（侧栏当年是 `bg-indigo-900`），而它已变成 `background:var(--panel)` 的浅色面，第二个 `<aside>`（课程帮助卡）是 `bg-white`。浏览器实测 `text-green-600`：正文 7.41、`<aside>` 内 2.75；修后 8.50 / 12.02 / 11.87
2. **成长报告里五个图标一个都没画出来。** JSX 被粘进拼出来的 HTML 字符串：`className` 解析成无人读的 `classname`；`<Icon/>` 是未知元素，而 **HTML 不认未知元素的自闭合**，它张着嘴吞掉后面的按钮文字（实测 `icon.textContent === "复制成长寄语"`）
3. **四个 RT 键定义了、零调用**，英文工作室发出去的报告工具栏是中文
4. **一条注释撑着一条断言（第五次）。** `_strip_comments` 不处理 `<!-- -->`，于是 `assert "RT.welcome" in report` 被注释满足；把调用点改回写死中文，测试仍然全绿
5. **加一份样式表就让 CMS 门禁瞎了 135 个类名。** `assets/*.css` 的 glob 加一个写死的文件名跳过 —— 豁免集 772 → 933，删掉 `.bg-indigo-600` 门禁说没问题。改成按 Tailwind preflight 指纹识别
6. **`npm ci` 自 v10.16.0 起就是坏的**（锁文件缺 tailwindcss）。发出去的字节没问题 —— 用修好的固定工具链重编，产物与线上逐字节相同；坏的是可复现性

**门禁自身修的**

- 应用侧检查改用受限角色，**拒绝退回 $USER**；换角色会让两条测试**静默跳过**（RLS 隐藏 `memberships`；role administrator 判据），两条都已改成真正运行
- 陈旧产物检查只看 18 个 JSX 里的 1 个；两处 `else` 在源文件不存在时报「已是最新」；一个绿勾盖住 8 项检查（含 app 启动必需的 asset manifest）
- 媒体检查在 worktree 里量的是另一棵目录树（`backend/media` 未跟踪、数据库跨 checkout 共享），且把「原文件不存在」报成「衍生图不完整」
- `ui_matrix` 汇总行带上分母，并新增 `--require-roles`

## 上一版四层身份（v10.16.0，2026-09-06）

| 层 | 精确事实 |
|---|---|
| Source | v10.16.0 运行提交 `ff7d3031e47f162588756f0a9d857074d5cd9540` 已推送到 `main`。两份独立审计交叉核实（51 条裁决：33 成立 / 13 部分 / 3 推翻 / 1 已过时 / 1 无法静态判定）后，0–G 八批全部落地：补课额度 BLOCKER、跟进日期静默清除、发票深链接、手机 Studio Admin 编辑区、CMS 错误边界、公开面四项、钱路径五处、外壳六处、语言三级回退与词典按后果补齐、待处理队列与首屏去重、Tailwind 构建期编译。本机 pytest `2265 passed, 6 skipped`，另有 2 条 RLS 构造测试失败 —— **对照实验：未改动的 `main` 以同一命令失败同样两条**，见「已知门禁缺口」。**零迁移。** |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.16.0.tar.gz`，SHA-256 `2a55be949227b1859c1082743c05901f6bba163edcc97e02014f20a3e904a0c7`；`BUILD_INFO commit=ff7d3031e47f162588756f0a9d857074d5cd9540`，mode=saas，built_at 2026-09-06T10:44:24Z。三方守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.16.0.tar.gz`，SHA-256 `1a3e63dcb6f1beabad8991460d95b814a3d2765c2fbc854680293e7647e3d84e`；同一提交，mode=standalone。双包通过校验和、BUILD_INFO、入口、排除项与解包冒烟。 |
| Production | `pwestudio.online` = **v10.16.0**，镜像 `studiosaas:10.16.0`；deep health `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 17.4%；内网与公网边缘各验一次。`http -> 301`、`https -> 200 tls=0.068 proto=2`。公开路由实测全 200：`/`、`/lets-paint-showcase/`、`/…/register`、`/…/showcase`、`/…/timetable`、`/…/cms`、`/assets/cms-tailwind.css`（39913B）、`/manual/`、`/pricing`。CMS shell 里已无 `<script src=…tailwindcss.js>`，样式表带 `?v=10.16.0&h=ac5d12573095621e`，静态兜底与 `noscript` 都在下发的字节里。`ui_matrix.py --base https://pwestudio.online`：**342 条断言、0 失败**（CMS 与 studio-admin 条目被跳过，见下方缺口）。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260906T104456Z.dump` 及同名 manifest（deploy 自动产出）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 本版做了什么

起点是两份同日、方法不同的独立审计：一份未起后端（源码判断 + 静态站），一份起了
真 PostgreSQL + 真 Chrome 登录实测。两份的结论直接冲突（一份列了四条 P0，另一份
写着「本轮没有证据支持全产品 P0」），所以先做的不是归纳，是**逐条核实**。

| 面 | 结果 |
|---|---|
| 补课额度 | **BLOCKER，两份审计都没找到。** 点「安排补课」会把额度不可逆地消耗掉、不排出任何课、并弹绿色成功提示。服务端返回 `{"ok":true,"exceptionId":null}`（生产实测）。四层同时错，其中第四层是 `occurrences()` 按系列星期几展开，补课按定义排在别的星期几——所以前三层修好后课表**依然**看不见它。`kind='makeup'` 在整个后端被写入一次、被读取零次 |
| 静默数据丢失 | 前台每天点的「已联系」会清空已保存的跟进日期（生产实测：`30 Sep` → `NULL`）。服务端**本来就实现了**「字段不给就保持原值」，只是从来没被这样调用过 |
| 钱的路径 | 六个月经营报表算在 500 条窗口上（造 600 笔流水验证）；课酬页两个按钮没有 onClick；Xero「排队积压单据」零确认且在未连接时可点；操作日志裸 catch 吞掉一半记录；CSV 按钮下载的是另一个数据集 |
| 韧性 | CMS 补上错误边界（三层）、shell 静态兜底与 `noscript`；401 不再强制登出，改为原地重登（**不落盘**，客户与交易数据不写浏览器存储） |
| 公开面 | 五条降级横幅合并为一条并加退避重试（不再盖住 hero）；课程卡片带上选课上下文；约课报错到字段级、机器码不再上屏；切语言不再丢失家长的查询结果 |
| i18n | 三级回退 + 一次迁移（默认值会把自己写进 localStorage，只读那个键等于没修）；词典按后果补齐 19 条 |
| 前端体积 | Tailwind 改为构建期编译：451KB 浏览器内 CSS 编译器 → 40KB 静态表，且不再有一段阻塞 React 的 CPU 工作 |
| 顺带修好的既有缺陷 | **CMS 所有对话框自 v8.4.2 起就没有遮罩层**（`bg-black/50` 解析为 `rgba(0,0,0,0)`，因为颜色值是 `var()`，Tailwind 无法加 alpha）。是逐类比对运行时与编译产物时撞见的 |

### 三条门禁自己的缺陷

1. `test_v961_wide_shell_uses_available_width_before_stacking` 断言的
   `minmax(220px, 280px)` **只存在于一条为了让它变绿而留下的注释里**，真实规则是
   `233px`。它把 `.workbench-layout` 整个删掉也照样通过。已改成读规则。
2. 原生对话框守卫只列 `window.confirm(`。改成规则后**第一次运行就抓到第二个**
   `window.prompt` —— Xero 清算账户科目号。
3. `workspaces.stale` 只比租户名，看不见模板漂移。已补一条测试：模板里定义的每个
   函数都必须出现在每个租户产物里；用旧产物验证过它会红。

### 已知门禁缺口 —— 已在 v10.17.0 修掉

（这一段保留原文所指的问题，结论已改。）本机 `verify_local.sh` 曾在任何单一数据库
配置下都无法全绿。原因不在被测代码里：**应用侧的检查是以超级用户连库的**，而超级
用户绕过 RLS，所以那两条隔离测试永远不可能通过。

正确配置是生产用的那一套（属主 / 应用两个角色）：

    STUDIOSAAS_DATABASE_URL=postgresql://studiosaas_app@localhost:5432/studiosaas_local_test
    STUDIOSAAS_OWNER_DATABASE_URL=postgresql://$USER@localhost:5432/studiosaas_local_test

`verify_local.sh` 现在自己发现受限角色，并且**拒绝退回 $USER**。实测
`STUDIOSAAS_REQUIRE_POSTGRES=1 bash backend/scripts/verify_local.sh` →
`All checks passed`，`2394 passed, 41 skipped`。


### 部署后验收（生产实测，2026-09-06，经带审计的支持会话）

本轮最重的三条在生产上逐条走了一遍，动作与今天早上审计时**完全相同**：

| 动作 | 发布前（今早实测） | 发布后 |
|---|---|---|
| 排一次补课（周五，系列是周二） | 额度消耗、`exceptionId: null`、任何名单上都没有这节课 | `2026-09-11 · Priya Raman · 16:00 · Marika Lund · kind=makeup · chargeable=false · counts_for_pay=true`，`exception_id` 存在，额度已消耗 |
| 设好跟进日期后只点「已联系」 | `30 Sep 2026` → `NULL` | `20 Oct 2026` → `20 Oct 2026`（保住） |
| 用发票 id 打开账单页 | 「还没有发票」、四个 KPI 全 `$0.00`（而工作室有 5 张） | 展开 INV-0004 明细，列表 `全部 5 / 逾期 2 / 未付清 3 / 草稿 1`；不认识的账户 id 返回 `404 No billing account with that ID.` |

顺带在生产上确认的三处：

- **补课对话框**：`window.prompt` 调用次数 **0**，日期是真的 `<input type="date">`（`min=2026-09-06`），
  对话框摆出学员、来源、有效期与「额度无法退回」。
- **对话框遮罩**：`color(srgb 0.129 0.106 0.098 / 0.5)` —— 自 v8.4.2 起 `bg-black/50`
  一直解析为 `rgba(0,0,0,0)`，本版修好，生产上可见。
- **CMS 支持模式横幅**：平台账号进到租户后台时，现在写着「你正在 Let's Paint Studio
  的后台内操作，每一步都会写进审计记录」并给出退出口；侧栏新增「使用手册」入口。

**演示数据的实际改动（`lets-paint-showcase`）**：为验证补课链条并归还审计中被消耗的那张
额度，把 Priya Raman 2026-09-15 的课按提前请假处理（产生新额度），再把补课排在
2026-09-11。净结果是一次改期，比审计后的状态更完整。Isla Moore 的报名状态停在
`contacted`、跟进日期已显式清空。支持会话已正常退出。

### 未能覆盖的验收

`ui_matrix.py` 的 CMS 与 studio-admin 条目在生产上被跳过：本机
`~/.studiosaas/showcase-credentials.txt` 是本地演示用的，对生产返回 401。
本版新增的 `assert_width`（手机 Studio Admin 编辑区）因此**没有在生产上跑过**，
它的证据来自本机对同一份样式表的 A/B 测量（375px：`34px 320px` → `375px`）。
要在生产上跑，需要一份生产 showcase 的凭据，那属于另一次决定。

## 上一版四层身份（v10.15.0，2026-09-03）

| 层 | 精确事实 |
|---|---|
| Source | v10.15.0 运行提交 `50e89dfcf4dcd29ebdd374ab094a8018d3a15ced` 已推送到 `main`。CMS 密度与排列一轮（工作台合并、排课页分标签、`Tabs` 原语滚动、对话框统一）+ 对外页面材质三条 + `hero_shape` 上配色管线 + 8 个 CMS 页面进浏览器门禁。本机门禁：smoke `73 passed, 0 failed`、租户隔离 `254 passed, 0 failed`、两个控制台冒烟通过、preflight clear；pytest `2177 passed, 6 skipped` 另有 2 条 RLS 构造测试失败 —— **对照实验：未改动的 `main`（c53d625）以同一命令失败同样两条**，属本机数据库角色所致，见下方「已知门禁缺口」。**零迁移。** |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.15.0.tar.gz`，SHA-256 `11c45ffbe531f81297edd227aa31c6763f2af91d204f41a6c04b22a80a3a9635`；`BUILD_INFO commit=50e89dfcf4dcd29ebdd374ab094a8018d3a15ced`，mode=saas。三方守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.15.0.tar.gz`，SHA-256 `109c7564d5c930cd968ed32eb7e86dfda9ba93057596ba47e85cfac404680946`；同一提交，mode=standalone。双包通过校验和、BUILD_INFO、入口、排除项与解包冒烟。 |
| Production | `pwestudio.online` = **v10.15.0**，镜像 `studiosaas:10.15.0`；deep health `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 17.2%；内网与公网边缘各验一次。`http -> 301`、`https -> 200 tls=0 proto=2`。公开路由实测：`/`、`/lets-paint-showcase/`、`/…/register`、`/…/showcase`、`/…/timetable`、`/…/cms`、`/assets/paper-grain.webp` 全部 200。`hero_shape` 对存量租户仍解析为 `organic`（显式值胜出，零视觉变化）。**本版改了 `tenant-template/`，四个租户工作区已重新生成，线上 `workspaces.stale=0`。** |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260903T033024Z.dump` 及同名 manifest（deploy 自动产出）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后发现并修正：门禁自己有两处配置错误

公网验收时 `/lets-paint-showcase/showcase.html` 与 `…/timetable.html` 返回 404。
不是回归 —— 公开面契约给出的地址**没有扩展名**
（`/v1/public/<slug>/surface` 的 `href` 就是 `/lets-paint-showcase/showcase`，
实测 200）。`ui_matrix.yaml` 里这两条路径一直写着 `.html`，也就是说
**矩阵里四个公开页面有两个从来没被真正检查过**，而它们的失败被当成了环境噪音。

同一类的第二处：报名页刻意没有站点导航（只有品牌标记），nav 契约对它不成立，
那 9 条断言一直在失败。改用通用那组（无横向溢出 + 触控区 ≥44px）。

修正后：**226 条断言 27 失败 → 406 条断言 0 失败。**

> 这两处修正是 `backend/scripts/` 下的开发工具配置，**不在已部署的运行包内**
> （构建于第 6 步，运行提交 `50e89df`），也不影响任何运行时行为。

### 本版做了什么（实测数字）

| 面 | 结果 |
|---|---|
| 工作台 | 桌面 2243→**1284**（−43%）、手机 3410→**1870**（−46%）；顶层块 10→7 / 11→8。四条同类琥珀提醒条合并为一个「需要注意」区，「最近操作」722px 改为一行入口 |
| 排课页 | 分「今日签到 / 排课设置」两个标签；面板 −83px、顶层块 5→3、**可见按钮 55→26**；新增整月展开（只存本地）与派生「未签到」 |
| 设置页 | `Tabs` 原语补上选中项滚动：375px 下七个分区**全部可见**（原后四个被裁到视口外，深链看不出选中什么） |
| 对话框 | CMS 最后一个裸 `window.confirm` 归零；未来日期签到与撤销签到的文案改为算术（`3 → 2 课时`） |
| 门禁 | `ui_matrix.py` 新增会话与 CMS 断言，8 个 CMS 页面进矩阵，**226 条断言**；首次运行即抓到 8 个 <44px 触控区，并暴露出一条只列三个字面量的黑名单式断言（已改为规则） |
| 对外页面 | `hero_shape` 新增 `auto` 跟随视觉风格（存量零变化，实测三租户）；深色带纸纹 soft-light `.14`（实测 6 色阶，带对照组）；课程分类水印；2px 阅读进度条 |

### 已知门禁缺口（v10.16.0 时的记录 —— 三条里有两条是错的，已在 v10.17.0 修掉）

原文说：换成 `studiosaas_app` 后 xero 夹具会产生 74 个错误，而且
`connect()` 会优先用 `STUDIOSAAS_MIGRATION_DATABASE_URL`。**两条今天都不成立。**
夹具早已改走 `_cms_sources.owner_connection`（18 个测试模块），读的是
`STUDIOSAAS_OWNER_DATABASE_URL`；`connect()` 只读
`STUDIOSAAS_DATABASE_URL` / `DATABASE_URL`。`verify_local.sh` 的 `env -u` 仍要
保留，但理由不同：六个脚本在 import 时调用 `db.use_owner_connection()`，会用迁移串
覆盖应用串，其中四个被测试 import。

媒体那条是真的，原因也不是「worktree 只有 20 个目录」：`backend/media` 是未跟踪的
运行时数据，而**数据库是跨 checkout 共享的**，所以在 worktree 里跑等于拿一份数据库
从没写过的目录去对账。v10.17.0 让 gate 自己解析主 checkout 的媒体根并把路径打出来。

`showcase.html` / `timetable.html` 在本 worktree 404 —— 未复核，仍属未知。

## 上一版四层身份（v10.15.0，2026-09-03）

| 层 | 精确事实 |
|---|---|
| Source | v10.15.0 运行提交 `50e89dfcf4dcd29ebdd374ab094a8018d3a15ced` 已推送到 `main`。CMS 密度与排列一轮（工作台合并、排课页分标签、`Tabs` 原语滚动、对话框统一）+ 对外页面材质三条 + `hero_shape` 上配色管线 + 8 个 CMS 页面进浏览器门禁。本机门禁：smoke `73 passed, 0 failed`、租户隔离 `254 passed, 0 failed`、两个控制台冒烟通过、preflight clear；pytest `2177 passed, 6 skipped` 另有 2 条 RLS 构造测试失败 —— **对照实验：未改动的 `main`（c53d625）以同一命令失败同样两条**，属本机数据库角色所致，见下方「已知门禁缺口」。**零迁移。** |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.15.0.tar.gz`，SHA-256 `11c45ffbe531f81297edd227aa31c6763f2af91d204f41a6c04b22a80a3a9635`；`BUILD_INFO commit=50e89dfcf4dcd29ebdd374ab094a8018d3a15ced`，mode=saas。三方守卫全等（BUILD_INFO == 本地 HEAD == `origin/main`）。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.15.0.tar.gz`，SHA-256 `109c7564d5c930cd968ed32eb7e86dfda9ba93057596ba47e85cfac404680946`；同一提交，mode=standalone。双包通过校验和、BUILD_INFO、入口、排除项与解包冒烟。 |
| Production | `pwestudio.online` = **v10.15.0**，镜像 `studiosaas:10.15.0`；deep health `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 17.2%；内网与公网边缘各验一次。`http -> 301`、`https -> 200 tls=0 proto=2`。公开路由实测：`/`、`/lets-paint-showcase/`、`/…/register`、`/…/showcase`、`/…/timetable`、`/…/cms`、`/assets/paper-grain.webp` 全部 200。`hero_shape` 对存量租户仍解析为 `organic`（显式值胜出，零视觉变化）。**本版改了 `tenant-template/`，四个租户工作区已重新生成，线上 `workspaces.stale=0`。** |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260903T033024Z.dump` 及同名 manifest（deploy 自动产出）。schema 仍至 `0047_xero_transport.sql`（**本版零迁移**）。 |

### 部署后发现并修正：门禁自己有两处配置错误

公网验收时 `/lets-paint-showcase/showcase.html` 与 `…/timetable.html` 返回 404。
不是回归 —— 公开面契约给出的地址**没有扩展名**
（`/v1/public/<slug>/surface` 的 `href` 就是 `/lets-paint-showcase/showcase`，
实测 200）。`ui_matrix.yaml` 里这两条路径一直写着 `.html`，也就是说
**矩阵里四个公开页面有两个从来没被真正检查过**，而它们的失败被当成了环境噪音。

同一类的第二处：报名页刻意没有站点导航（只有品牌标记），nav 契约对它不成立，
那 9 条断言一直在失败。改用通用那组（无横向溢出 + 触控区 ≥44px）。

修正后：**226 条断言 27 失败 → 406 条断言 0 失败。**

> 这两处修正是 `backend/scripts/` 下的开发工具配置，**不在已部署的运行包内**
> （构建于第 6 步，运行提交 `50e89df`），也不影响任何运行时行为。

### 本版做了什么（实测数字）

| 面 | 结果 |
|---|---|
| 工作台 | 桌面 2243→**1284**（−43%）、手机 3410→**1870**（−46%）；顶层块 10→7 / 11→8。四条同类琥珀提醒条合并为一个「需要注意」区，「最近操作」722px 改为一行入口 |
| 排课页 | 分「今日签到 / 排课设置」两个标签；面板 −83px、顶层块 5→3、**可见按钮 55→26**；新增整月展开（只存本地）与派生「未签到」 |
| 设置页 | `Tabs` 原语补上选中项滚动：375px 下七个分区**全部可见**（原后四个被裁到视口外，深链看不出选中什么） |
| 对话框 | CMS 最后一个裸 `window.confirm` 归零；未来日期签到与撤销签到的文案改为算术（`3 → 2 课时`） |
| 门禁 | `ui_matrix.py` 新增会话与 CMS 断言，8 个 CMS 页面进矩阵，**226 条断言**；首次运行即抓到 8 个 <44px 触控区，并暴露出一条只列三个字面量的黑名单式断言（已改为规则） |
| 对外页面 | `hero_shape` 新增 `auto` 跟随视觉风格（存量零变化，实测三租户）；深色带纸纹 soft-light `.14`（实测 6 色阶，带对照组）；课程分类水印；2px 阅读进度条 |

### 已知门禁缺口（不是本版引入，需单独一轮）

`backend/scripts/verify_local.sh` 在本机无法全绿，且与本轮改动无关：

- `STUDIOSAAS_DATABASE_URL` 指向超级用户时，`test_tenant_isolation_by_construction`
  的两条构造测试失败 —— 它们要求应用以受限角色连库，而超级用户绕过 RLS。
- 换成 `studiosaas_app` 后这两条通过，但 `test_xero_transport` 等夹具因没有租户
  上下文被 RLS 拒绝插入，变成 74 个错误。保留 `STUDIOSAAS_MIGRATION_DATABASE_URL`
  能救夹具，但 `connect()` 会优先用它，于是 RLS 两条又回到失败 ——
  `verify_local.sh` 的 `env -u` 正是为了防止属主 URL 泄进 pytest。
- 另有两项本机环境失败：媒体衍生图在主 checkout（106M / 299 个租户目录），
  这个 worktree 只有 20 个而数据库是共享的；`showcase.html` / `timetable.html`
  在本 worktree 返回 404。

**对照实验：未改动的 `main`（c53d625）以同一命令失败同样两条 RLS 测试。**

## 上一版四层身份（v10.14.0，2026-08-24）

| 层 | 精确事实 |
|---|---|
| Source | v10.14.0 运行提交 `ba6c89774e5106349bfd8d94c2a0fdc43f8e91d2` 已推送到 `main`。Living Studio System 将 Portal / Register / Operations CMS / Studio Admin 串成一个空间故事；HTML 为事实层，浅/深海报 → Canvas → Three.js 渐进增强。PostgreSQL-required gate：`2118 passed, 8 skipped`；租户隔离 `254 passed, 0 failed`；legacy smoke `73`；两个控制台 smoke 通过。 |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.14.0.tar.gz`，SHA-256 `d140cb435c954b82bcbb994049d47e69658b441821a4885ba8adff1eea1fdc67`；`BUILD_INFO commit=ba6c89774e5106349bfd8d94c2a0fdc43f8e91d2`，mode=saas。 |
| Package / Edition | `dist/PWE-Studio-Edition-10.14.0.tar.gz`，SHA-256 `0566e37982c1e542c21eccb039cc9b70b8e18fdb4451928bd99be725e65ebb28`；同一提交，mode=standalone。 |
| Production | `pwestudio.online` = v10.14.0，镜像 `studiosaas:10.14.0`；deep health `db=ok`、`mode=saas`、`workspaces.stale=0`、`themes.unreadable=0`、5 个租户、磁盘 19.1%；`http -> 301`、`https -> 200 tls=0 proto=2`。375px Canvas、1440px Three.js、英文/中文单 H1、零横向溢出、控制台无警告。线上 Three.js 文件 SHA-256 与提交逐字节相同，immutable，条件请求 304。 |
| Backup / migration | 部署前 dump `studiosaas_studiosaas_20260824T034213Z.dump` 及 manifest；volume `pwestudio-volumes-20260824T034214Z.tar.gz`。schema 仍至 `0047_xero_transport.sql`（本版零迁移）。 |

## 更早版本 · 四层身份（v10.12.3，2026-08-22）

| 层 | 精确事实 |
|---|---|
| Source | v10.12.3 发布提交 `474a4d8`（链：`822f136` 卫生+钱与权限 → `0d272cd` 结算租户可重置 → `38b7131` **CMS 登录修复** → `474a4d8` 发布账本） |
| Package / SaaS | `dist/PWE-StudioSaaS-aws-10.12.3.tar.gz`，SHA-256 `11a5a141b15e7216f752a2ee6bf3c3869e7a65de81cf687981e6f1d548ef891c`（三方守卫全等） |
| Package / Edition | `dist/PWE-Studio-Edition-10.12.3.tar.gz`，SHA-256 `e0477d2d246d0e1e982cc47e47d8ed8f0e17b9552a974c161d4417a113b54c66` |
| Production | `pwestudio.online` = v10.12.3；deep health `db=ok`、`mode=saas`、`stale=0`。**CMS 登录已恢复**（自 v10.11.0 起对所有租户 404，线上实测：错口令 401 带人话、未知 slug 仍 404、家长预约 400 走校验不再 500）。两间样板租户已按新内容包重播种：开票主体各自独立（Paradise Production / Zhiyin Music Pty Ltd，ABN 均为校验位不合法号），单号 `INV-####` 与 `music-####`，生日铺满全年、14 天窗口各 1 人，启蒙班学员 6 岁与 5 岁落在适龄内；Xero 侧各 0 连接 0 网关状态、加购有效（不再伪造无 token 连接） |
| Backup / migration | v10.12.1 部署前 dump（deploy 自动产出）；schema 仍至 `0047_xero_transport.sql`（三个补丁版本零迁移） |

完整证据见 `docs/handoff/claude/2026-08-16-v10.8.0-round.md`（v10.8.0）与 codex/001（v10.7.1 历史）。

## 最新轮次

- **2026-10-10（Claude）v10.20.7 至 v10.20.10 —— 主机位置更正、表单提交、PWE Assist 窗口、隐私政策的三处措辞**（四版都**已发布、已部署**；`dd6610e`、`40ba01b`、`b73dea7`、`7bdf353`）：
  轮次文件 `docs/handoff/claude/2026-10-10-assist-followups.md`。`fix/assist-knowledge-cleanup` 已推送，CI gate 通过；
  `feat/assist-widget-form` 只在本机的 worktree 里，带着等 Lee 过目的隐私政策草稿。读页面时发现四个公开页面写的主机位置是错的，见「等 Lee」。
- **2026-10-10（Claude）v10.20.6 —— Assist 知识的四个地址（A 块）**（**已发布、已部署**，`d002008`）：
  轮次文件 `docs/handoff/claude/2026-10-09-assist-knowledge.md`。应用新增四个只读地址，把 product site 的文字
  发布给 PWE Assist。内容来自渲染页面的同一组函数；任何一处出错，四个地址都返回 503。
- **2026-10-09（Claude）v10.20.5 —— 英文第三批**（**已发布、已部署**，`d5d2b91`）：同一份轮次文件的「第三批」一节。
  覆盖检查的去注释有洞，设置页等处一直没被检查到；已修，新暴露的 48 句已补。
- **2026-10-09（Claude）v10.20.4 —— CMS 英文覆盖，和两条用词裁定**（**已发布、已部署**，`411f78b`）：
  轮次文件 `docs/handoff/claude/2026-10-09-english-coverage-and-noun-rulings.md`。静态中文没有英文词条的从 579 句降到 0 句无理由的；
  覆盖测试扩到全部 CMS 源文件。程序拼出来的句子 245 句里 174 句原先出中文，现在 0 句无理由的。公开页面的「作品」改用 `%WORK%`；`Insights` 导航组改为 `Analytics / 数据分析`。
- **2026-10-09（Claude）v10.20.3 —— 充值页的英文补齐，字典用词随版本带上**（**已发布、已部署**，`3a7b36a`）：
  轮次文件 `docs/handoff/claude/2026-10-09-v10.20.3-topup-english.md`。发布前在浏览器里看充值页：
  英文的退款分页一半是中文，提交按钮也是；课包列表写 `1 credits`。补 22 条词条。
  其它面板的英文覆盖没有做，上界 579 句，见轮次文件。
- **2026-10-09（Claude）两本字典改用术语表已定的词**（界面文案，`fdc488a`、`d21927d` 已在 `main`，随 v10.20.3 发布）：
  轮次文件 `docs/handoff/claude/2026-10-09-wording-dictionaries.md`。课包、课时、官网三组词按术语表改；删 11 条死键；
  `check_terminology.py` 加 3 条规则。作品和 Insights 两组等 Lee 定。
- **2026-10-08（Claude）v10.20.2 —— CMS 英文词典恢复，CI gate 在 werkzeug 3.1.9 下转绿**（**已发布、已部署**，`dc15be4`）：
  轮次文件 `docs/handoff/claude/2026-10-08-v10.20.2-cms-dictionary.md`。`cms-i18n.js` 少一个逗号，
  CMS 自 v10.16.0 起没有英文模式；补回并加执行两份词典的回归测试。CI 从 `a03cfa4` 起红：
  werkzeug 3.1.9 去掉文件名里的反斜杠，`..\logo.png` 变成 `..logo.png`。上传守卫改为直接拒绝 `..`。
- **2026-10-07（Claude）STE-lite v1 写作规则与文档术语表**（文档，**未 bump、未部署**）：新建根目录 `CLAUDE.md`（首行 `@AGENTS.md`，含写作规则、适用范围、pwe-clinic 关系与文档术语表），本轮不另写轮次文件。
- **2026-09-17（Claude）仓库清理 —— 远端分支、旧 stash、路演 deck 的生成器、旧发布包**（文档 / 销售素材，**未 bump、未部署**）：
  轮次文件 `docs/handoff/claude/2026-09-17-repo-housekeeping.md`。`origin` 上除 `main` 外的 22 个分支全部删除
  （2 个未合并的尖端 SHA 记在轮次文件里）。从一个五周前的 stash 里找回了路演 deck 的生成器——
  8 月 18 日那一轮正因为找不到它才记下「deck 无生成器」。它落后于已跟踪的 `.pptx`（$199 / 100·500·1000），
  已按迁移 0046 与现行 deck 校正后入库，并改为**不会覆盖** deck；说明见 `docs/sales/ROADSHOW_SOURCE.md`。
- **2026-09-17（Claude）GitHub release gate：60 次 0 绿 → 绿，且证明还能红**（CI / 测试，**未 bump、未部署**）：
  轮次文件 `docs/handoff/claude/2026-09-17-ci-gate-repair.md`。CI 一直以超级用户连库（RLS 无条件失效，
  两条隔离测试**正确地**失败），外加一条只有 3.11 才会坏的自测。照 `verify_local.sh` 的配方改了工作流；
  红灯后面还藏着两步从未在 runner 上执行过的东西，一并修了。
- **2026-09-17（Claude）迁移之后的收尾 —— 让编排脚本也指向真正在服务的那台机器**（工具 / 测试 / 文档，**未 bump、未部署**，生产仍是 v10.20.1）：
  轮次文件 `docs/handoff/claude/2026-09-17-post-migration-tidy.md`。v10.20.1 是绕开
  `release.sh` 手工发的——它的第 8 步仍调 AWS 脚本，会被上一轮的守卫拒绝。本轮把它接到
  `pwestudio_arm.sh`，给那个此前**零测试**的脚本补上行为测试（shim 掉 ssh/curl，逐条弄红过），
  并把「带迁移的版本不能就这样发」从散文变成脚本里的拒绝。runbook 与 `README_AWS.md`
  里那段手敲的 compose 命令——正是首次真部署失败的那一条——已删。
  **下文各版写作 `dist/…` 的旧发布包已不在 `dist/`**：同日稍后按 Lee 的决定，本机只保留
  当前版（`dist/`）与此前最新两版 v10.19.0 / v10.20.0（`achieve/dist/`，SHA-256 已核对）；
  更早的包已移出。下文记录的哈希仍是那些版本的身份凭据，包可由对应 commit 重建。
- **2026-09-17（Claude）v10.20.1 给现在的生产主机补一条有守卫的发布路径**（**已发布、已部署**）：
  轮次文件 `docs/handoff/claude/2026-09-17-oracle-deploy-path.md`。生产 9-17 迁到
  Oracle ARM 之后，仓库里通往它的只有散文；而默认的部署脚本指着仍在运行的旧机，
  跑下去会「成功」且不改变任何人看到的东西。本版补 `deploy/oracle/pwestudio_arm.sh`
  并给两条路径都装上同样的两道守卫，然后**用它真的发一次**。
- **2026-09-12（Claude）v10.20.0 后台层级 —— 一页一个主操作，一个数字只说一遍**（**已发布、已部署**）：
  轮次文件 `docs/handoff/claude/2026-09-12-back-office-hierarchy.md`。用真实会话把
  CMS、Studio Admin、Platform Admin 走了一遍并按「填色对页面底色的对比度」给控件
  分档，再据实下刀。**我自己有五条观察没能通过实测，已在轮次文件里逐条更正**——
  其中「87% 控件是实底」把淡色底也算成了实底，真正有问题的只有两个页面。
- **2026-09-12（Claude）v10.19.0 品牌对齐 R1 —— 先补网，再改样式**（**已发布、已部署**）：
  轮次文件 `docs/handoff/claude/2026-09-12-brand-realignment-r1.md`，核查结论页
  <https://claude.ai/code/artifact/c6ef01d2-8e68-4c69-90f6-251f209226e5>。
  依据 `23-PWE Studio SaaS 风格与内容对齐·变更单.md`（v2.4）与本会话的只读核查：
  变更单 21 条里 16 条前提要改（2 条照做会制造它自己要修的缺陷），另发现 23 条它
  没写的。这一版做 R0（回写 v10.18.0 的部署事实）+ R1：三张给 L1 补的网、五个改成
  能红的门禁、P0 四条、P1 七条、L1 门户观感、L2 租户站。新门禁在本轮当场多找出
  17 条缺陷，其中 6 条 hover 态是逐条规则的检查看不见的。五个提交。
- **2026-09-11（Claude）v10.18.0 房子上线前置 —— 产品首页搬到 `/studio`**（**已发布、已部署**；
  轮次文件当时写的「未推送、未打包、未部署」已于 2026-09-12 按实测更正）：
  轮次文件 `docs/handoff/claude/2026-09-11-pwe-house.md`。`/studio` / `/zh/studio/`
  成为产品首页的规范地址（`/`、`/zh/` 本版仍渲染首页，留给 nginx 遮住，下一版再 301）；
  `RESERVED_SLUGS` 加入房子的前缀与本应用自己的根地址（26 → 49）；根 PWA manifest
  不再以 `/` 起步、`sw.js` 升缓存版本、CMS 壳按租户盖 manifest；robots 列出
  `sitemap-pwe.xml`；`/studio/llms.txt`；品牌文字换成「PWE · 天域 = 房子」的三层
  结构，租户页脚 `Powered by PWE`，产品站署名 `PWE · 天域出品`。零图标改动、零迁移。
  顺手修了定价页语言切换指向首页、跳过链接跨页两个既有缺陷。
- **2026-09-06（Claude）v10.16.0 两份审计的交叉核实与 0–G 八批修复**（**已发布**）：
  方案 `docs/design/Consolidated_Improvement_Plan_2026-09-06.md`（含生产实测附录 A
  与执行记录附录 B）；两份原始审计 `docs/design/UX_Review_2026-09-06.md`、
  `docs/design/User_Experience_Review_Verified_2026-09-06.md`，证据目录
  `docs/design/ux-review-2026-09-06/`（33 张截图）。**这三样此前只在一台笔记本上
  存在，从未提交** —— 一份只有一个人打得开的证据不是证据；2026-09-17 补交。
  51 条裁决、8 个提交、17 个新测试文件。F 与 G 同版发布是对本方案自己「G 独占窗口」
  一条的**明确偏离**：那条规则的理由是当时没有任何门禁能看见构建期编译的失败，
  所以先建了 `test_tailwind_build.py`（去掉一个 content 路径 → 570 个类缺失、
  产物 40KB→9KB），再做迁移。
- **2026-09-03（Claude）v10.15.0 CMS 密度与排列 + 对外材质**（**已发布**）：
  轮次文件 `docs/handoff/claude/2026-09-03-cms-density-and-material.md`。
  工作台四条同类提醒条合并为一个「需要注意」区、`最近操作` 722px 改为入口
  （桌面 −43%、手机 −46%）；排课页分「今日签到 / 排课设置」（可见按钮 55→26）
  并新增整月展开与派生「未签到」；`Tabs` 原语补上选中项滚动（375px 下设置页
  后四个分区原本被裁到视口外）；CMS 最后一个裸 `window.confirm` 归零，确认文案
  改为算术；8 个 CMS 页面进 `ui_matrix.py`（226 条断言，首跑抓到 8 个 <44px
  触控区，并暴露一条黑名单式空断言）；`hero_shape` 新增 `auto` 跟随视觉风格
  （存量零变化）；深色带纸纹、课程分类水印、2px 阅读进度条。零迁移。

- **2026-08-24（Codex）v10.14.0 Living Studio System 品牌首页**（**已发布**）：
  `product-home.html` 以“一个系统、四个相连界面”为核心重构；语义 HTML 承担
  内容、SEO 与转化，浅/深静态海报先显示，移动/减弱动效走 Canvas，合适桌面
  再动态加载自托管 Three.js。Portal、Register、Operations CMS、Studio Admin
  保持普通链接；Data Saver、WebGL2 不可用、context lost 均 fail-open 到完整页面。
  运行提交 `ba6c897`，双包、备份、deep health、公开路由、资产哈希、浏览器矩阵
  均验收；本版不改租户主题、数据模型、权限或 API。

- **2026-08-23（Claude Opus 5）层 2 前两步落地 + 角色权限的事实与取舍**（**已发布 v10.13.0**）：
  `docs/handoff/claude/2026-08-23-two-page-refactor-and-roles.md`
  —— 层 2 ①`?section=` 按 tab 作用域解析并按角色收敛；层 2 ②设置页七个
  `hidden` 面板换成 `Tabs`/`TabPanel`，六块共享内容各归其位，删掉不可达的
  弹窗分支与 133 行 `{false && …}` 死代码；排课页删掉重复的生日横幅，并修掉
  工作台生日**跨年那一周整周漏人**的算法。实测 4 角色 × 8 section = 32 例、
  全量 `2840 passed`。两个只有跑起来才会现形的坑：hook 写在
  `cms-app.jsx:3098` 的 `if (!loggedIn) return` 之下会触发 React #310 整页空白；
  `actorRole` 首帧为空会把合法的 `?section=` 提前收敛掉。
  同一轮内接着定了角色（前台整拿 `attendance:write`、staff=助教收成 teacher
  的真子集）、按 `/code-review` 的四条判定全修，并**落地了排课页重排**：
  第一行学员的 top 桌面 898→**542**（首屏 900）、手机 1124→**634**（首屏 844），
  桌面首屏从 0 行学员变成 5 行；顺手修掉排课 #4/#5/#6/#7 与截图脚本
  `next_class_date()` 往后找日期导致**手册最忙的一页每个按钮都是灰的**。
  排课 #8「≤360px 周视图重叠」实测**不复现**，未改。
  已复核 `PATCH /students/<id>` 只带 `balance` 时**既无 `actor_user_id`
  也无 audit 行**（已修）。排课页阶段二（页内标签）尚未开始，清单见
  `docs/design/CMS_Roster_Split_Plan.md` 第 9–19 步。
  **发布前又跑了一轮对抗式复查（该文「十一」节），推送前拦下一个越权**：
  给前台 roster 标签页，把 `canWriteScheduling` 里那条我自己判定为「死代码」的
  `front_desk` 激活了，于是前台能改「请假规则」——课酬与账单口径——而同一版
  明确不给它 `payroll:read`。新增 `scheduling:policy:write`（仅 Owner/Manager）
  修掉。同轮还修：`GET /class-bookings` 一直无权限判断却返回每个约课家庭的
  姓名与手机（改判 `class_bookings:review`，teacher 实测 403）；本轮新加的
  `firstRowInFold` 断言**在 bug 上也通过**（898 < 900）；改中文把 i18n 字典键
  改成了孤儿，英文界面回退成中文；课时流水的 `actor_user_id` 存了但日志查询
  没 select（60/60 现在带操作人）。全量 `2848 passed`，门禁 `All checks passed`。
- **2026-08-22（Claude Opus 5）v10.12.3 —— CMS 登录自 v10.11.0 起就是坏的**：
  `docs/handoff/claude/2026-08-22-hygiene-and-money-paths.md`（「四·六」节）
  —— 拆包（`cfab504`）把 `api_v1.py` 变成包，两处**函数体内**的单点相对导入
  含义随之改变：`auth.py` 的 `from .tenant_context import`（CMS 登录）与
  `public.py` 的 `from .services.student_access import`（家长预约）。
  前者的 `ModuleNotFoundError` 被 `except Exception` 收成 404「Unknown tenant」，
  **对每个租户、每次登录**；两天没人发现，因为大家都还揣着有效会话——直到
  重播种把会话清掉。后者每次提交 500。两处改回包根，except 收窄到真正表示
  「无此租户」的两个异常，登录框改显示 `message` 而非机器码 `not_found`。
  新增 AST 静态测试（函数体内导入靠 import 模块测不到；用文件系统而非
  `find_spec`，否则一处坏会让同包全部误报）。全量 `2840 passed`。

- **2026-08-22（Claude Opus 5）v10.12.2 —— 记过结算的演示租户重置不了**：
  同上一条 handoff 的「四·五」节。`_clear_showcase` 漏清两张引用钱层的表：
  `credit_financial_links`（RESTRICT）与 `financial_operation_requests`
  （SET NULL 但被 BEFORE UPDATE 触发器拒绝，报出来是「幂等键不能配不同的载荷」）。
  **既有缺口**，只在租户真的走过一次结算后才有行，所以只播种的本地永远测不出来；
  v10.12.1 上线后第一次线上重播种就炸了。走真实结算接口复现并验证（手造行会被
  `assert_credit_financial_link_is_legal` 挡下）；第一次只修一张，重跑才炸出第二张。
  全量 `2839 passed`。

- **2026-08-22（Claude Opus 5）会面卫生 + 钱与权限 —— v10.12.1**：
  `docs/handoff/claude/2026-08-22-hygiene-and-money-paths.md`
  —— 播种器里最后十处美术字面量与 index 算术搬进内容包（开票主体、ABN、单号前缀
  `music-`、生日与年龄、充值手续费、教师薪酬），并停止伪造无 token 的 Xero 连接与
  「映射已确认」。签到路径三修：已签到改按日期查考勤（原先全局 `LIMIT 500` 会导致
  四十天前的记录掉窗、批量签到二次扣课时）、未来日期当面确认、批量确认框点名日期、
  失败给原因。工作台四处写死的「画艺大进」改走租户模板（其中两处在 `sms:` body 里）。
  **并降级了我自己两轮前报错的一条**：front_desk 读到银行账号不是越权 —— 同样的字段
  经 `GET /billing/invoices/<id>`（`billing:read`）本来就到他手里，因为收款账户印在
  每张发票上；真正成立的只是开票面板把 `canManage` 传成了 owner+manager。
  全量 `2838 passed`；门禁 All checks passed。

- **2026-08-22（Claude Fable 5）Sinobeats 会后 —— Xero 链路诊断，只读不动**：
  `docs/handoff/claude/2026-08-22-xero-meeting-followup.md`
  —— Demo Company 没收到发票是**从未推送**：音乐租户 `push_enabled=false`、试跑从未
  完成、队列 0 条；「不流畅」是播种器伪造的无 token 连接让 `refresh-check` 409。
  即便开关打开，音乐 `INV-0001..6` 会与美术样板撞号（同一个 Demo Company）被守卫
  逐张拒绝 → 音乐包要自带单号前缀。Q2：发票与付款都到 Xero，但付款在 Demo Company
  里全部 Unreconciled（无流水行可配）；**`clearing_account` 选项传输层从未实现**，
  而 Sinobeats 用 Square，这是它的必经路径。真账本有一条死作业（本地已作废，重放即
  skipped）。UI 三份方案原样未动。

- **2026-08-21（Claude Opus 5）音乐样板租户 —— 播种器泛化成「行业内容包」**：
  `docs/handoff/claude/2026-08-21-music-showcase-pack.md`
  —— `reset_professional_demo.py` 改为按包播种（`--pack art|music`），每个包自带
  确认短语；**修掉「重置演示租户」按钮永远重建美术租户的地雷**（租户决定包，无包
  认领即拒绝）。九组文案/数据从播种器搬进包模块，其中 `BILLING_LINKS`／
  `ATTENDANCE_COURSE_INDEX`／`REGISTRATION_ANSWERS` 原本是**写死的索引算术**，
  在音乐名册上会安静产出自相矛盾的演示。新增音乐包 `music-studio-showcase`
  （知音音乐，growth，12 学员／9 课／22 个素材），装配时另修 logo 被切断、
  manifest 学员索引错位、「两台钢琴」标题与正文矛盾、凭空多出第五个房间。
  以及两个包把凭据写进同一个文件（环境变量改为给目录、包给文件名）。
  美术包输出逐字未变；全量 `2832 passed`。**上线须先手工给线上租户打
  `settings.professional_demo=true`，否则播种器会（正确地）拒绝。**

- **2026-08-20（Claude Fable）v10.11.1 运维卫生轮 —— A/B 两档清单一次做完**：
  `docs/handoff/claude/2026-08-20-ops-hygiene-round.md`
  —— 集成页 Beta 徽标（含移除触发条件）；两组双语标签对齐；**演示页「数据每晚
  重置」不实声明纠正**（定时器从未存在，手动重置是既定决策；模板改动随部署经
  entrypoint 的 regenerate 生效）；控制台冒烟进入发布门禁（自起实例、无 Chrome
  显式跳过）；`prune_dist.py` 释放 1.20 GB（dist 1.3G→178M）；**OPS-03** 线上
  nginx 收编（发现仓库零记录的 paradise-production 片段）；**OPS-04** 备份口令
  离开 argv（此前 `/proc/*/cmdline` 全局可读）。另：仓库根一份 0644 私钥在
  iCloud 里——核实从未进过 git，与 `~/.ssh` 正本逐字节相同，已移出。

- **2026-08-20（Claude Fable）v10.11.0 结构重构轮 —— P1–P4 全案一步到位**：
  `docs/handoff/claude/2026-08-20-structure-refactor.md`
  —— api_v1.py 15,926 行拆为 11 域包（url_map 191 条 + AST 394 符号机器等价）；
  cms-app.jsx 拆出 components.jsx + 7 panel（48 张截图流水线实拍验证）；
  i18n 引擎合一（fail-open）+ 重复键门禁（首跑清 52 个存量重复）；
  PBKDF2 合一（双 legacy 格式兼容，测试先行）；两控制台 4,200 行内联脚本
  外置为版本化资产 + 新增真浏览器冒烟（首跑抓出 studio-admin 登录静默失败
  并修复）。行为零变化；发布证据见下方四层身份表。

- **2026-08-19（Claude Fable）X4 接入完成 + v10.10.2/v10.10.3 —— 真实账本推送开启**：
  `docs/handoff/claude/2026-08-19-xero-x4-real-ledger.md`
  —— 真租户 `lets-paint-studio` 全向导对真账套走通：连 PWE GROUP PTY LTD
  （v10.10.2 按授权事件选组织实测生效）、试跑 clean、推送开启；
  首单 **LPS-INV-0002** 在真账本肉眼可见、对账 0 差异。
  途中现场抓到 **Xero POST 按单号 upsert 会改写账本现存单据** → v10.10.3
  同号冲突守卫（创建前按号预查，撞号死信）+ 真租户单号改 LPS- 前缀。
  结算月进行时；X4 出口 = 一个自然月 0 人工修账。

- **2026-08-19（Claude Fable）v10.10.0 + v10.10.1 —— Xero X3 外发 transport 与过闸修复**：
  `docs/handoff/claude/2026-08-19-xero-x3-transport.md`
  —— 队列消费真上线：迁移 0047（退避住行里 + 链接带 org）；`xero_transport.py`
  （精确分值推送、Contact 客户键 upsert、invoice/credit_note/payment(按 allocation)、
  失败分类退避/死信、backfill、逐张对账、demo cycle）；三处入队钩子；
  push-now/backfill/reconciliation/queue 四条 API；gate 的 demo_run 变真跑；
  systemd timer + `lightsail_ctl exec-app` + 安装脚本；集成页映射编辑器与队列操作面；
  产品真话契约与 FAQ/Demo_Runbook 翻到「门后单向推送」。
  测试 12 项新增，全量 2857 通过。四层身份表随部署闭环更新。

- **2026-08-19（Claude Fable）v10.9.3+v10.9.4 —— Xero 连接打通（invalid_scope →
  wrong apps scopes → 首个成功连接）**：
  `docs/handoff/claude/2026-08-17-xero-x2-round.md`（2026-08-19 更正节）
  —— v10.9.3：`invalid_scope` 根因是 Xero scope 换代（2026-03-02 后创建的应用只拿
  细粒度 scope），改细粒度集并携带四轮压队修复（0046 套餐上限、字段类型下拉、
  CMS 与 admin i18n、手册截图/路演材料）一并发布。
  v10.9.4：细粒度集仍被拒（`Requested wrong apps scopes`），线上二分定位
  `app.connections` 与 `accounting.settings.read` 不被 authorize 放行，终稿
  `openid profile email accounting.invoices accounting.payments accounting.contacts
  offline_access`；Demo Company (AU) 连接 ✔ / 取消 ✔ / 自愈 ✔，断开重连随 v10.9.4 收口。
  四层身份表随部署闭环更新。

- **2026-08-19（Claude Fable）两处漂移按线上对齐**：
  `docs/handoff/claude/2026-08-19-two-drifts-aligned.md`
  —— 套餐学员上限 100/500/1000 → 50/250/500（新增 `0046`；只改基线种子无效，
  因为 `0021` 会把 growth 抬回 1000，实测新库才发现），价格只改基线不进迁移；
  报名字段类型下拉不再把枚举当标签（value 仍是 text/textarea/select）。未部署。

- **2026-08-19（Claude Fable）admin-i18n.js 审计（Studio Admin / Super Admin）**：
  `docs/handoff/claude/2026-08-19-admin-i18n-audit.md`
  —— 与 CMS 同三类缺陷：13 个重复键（`Support` 被「支持」覆盖掉配色角色「辅助色」）、
  About 的 24 个生成式字段名读作「Highlight 3 Body · 中文」、observer 不监听属性。
  另修一条为页面从未产出的措辞而写的规则（`Signed in: ` vs 实际的 `Signed in as `）。
  未改 JSX，未升版本号，未部署。

- **2026-08-18（Claude Fable）CMS 英文界面三处修复**：
  `docs/handoff/claude/2026-08-18-cms-i18n-measure-words.md`
  —— 量词短语改为整句渲染（碎片条目 `['人）', ')']` 靠删字蒙混，渲染成 `(12 )`）；
  字典 10 个重复键（`已作废` 曾被动作词覆盖成 `Void`）；observer 不监听属性，
  导致 placeholder/title/aria-label 只在挂载时翻译过一次。界面文案残留中文
  214→0（余下 34 处是租户数据）；未升版本号，未部署。

- **2026-08-18（Claude Fable）销售材料对齐 v10.9 + 手册截图整套刷新**：
  `docs/handoff/claude/2026-08-18-roadshow-deck-refresh.md`
  —— deck 定价页对齐线上 plans 表（$189/50/250/500/席位）并新增「账务与 Xero」页（10→11 页），
  13 张截图全部换本地实拍；朋友圈软广告 v10.9 包重制；播种器发票快照缺陷与 v10.9.2 轮
  独立撞出同一修法，以已发布的 v10.9.2 版本为准。第三轮修掉 `capture_manual_shots.py`
  两处缺陷（中文侧写成短标签「学员」；`OPEN_FIRST_STUDENT` 死匹配且调用处静默丢弃结果，
  05-portfolio 一直拍成学员列表而非手册说的作品集区块），手册 48 张按单一 v10.9.2 基线
  整套重拍（33 张实质变化），`asset-manifest.json` 已重建。未升版本号，随下次发布上线。

- **2026-08-17（Claude Fable）v10.9.2 手册第 10 章截图修复轮**：
  `docs/handoff/claude/2026-08-17-manual-invoicing-screenshots.md`
  —— docs+assets 最小发布；播种器与捕捉脚本各修一处。

- **2026-08-17（Claude Fable）v10.9.0 Xero X2 轮**：`docs/handoff/claude/2026-08-17-xero-x2-round.md`
  —— OAuth 连接流（发布证据随部署闭环）。

- **2026-08-17（Claude Fable）v10.8.0 执行轮**：`docs/handoff/claude/2026-08-16-v10.8.0-round.md`
  —— Batch A–F 全量实现（发布证据在该文件随部署闭环）。

- **2026-08-16（Claude Fable）全面体检与下一轮方案（docs-only）**：
  `docs/handoff/claude/2026-08-16-full-system-audit.md`；
  权威方案：`docs/design/Full_System_Audit_Plan_2026-08-16.md`（rev2，含 Batch A 界面缺陷、
  Batch E 账务/学员优化、Batch F Xero 路线图、OPS 暂缓决定与触发条件）。
- **v10.7.1 发布轮（codex）**：`docs/handoff/codex/001-…`（发票打印修复与发布闭环）。

## 历史存档

- `docs/handoff/codex/index.md` — codex 时代全部 95 节（v7.x → v10.7.1），原文原序。
