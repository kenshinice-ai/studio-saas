# PWE Studio — Release Notes and Acceptance Evidence

## v10.22.6 — 公开页面更稳妥地显示工作室名称

**零迁移，正常使用时你看不到任何变化。**

- 报名、作品和课表这几个公开页面，现在用更稳妥的方式处理工作室名称。名称里即使有尖括号或 `&` 这类符号，页面也照常显示，不会出错。
- 这是一次安全审查后的修复。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.5 — 「blog」不再能用作工作室地址

**零迁移，正常使用时你看不到任何变化。**

- pwestudio.online 上新开了博客（`/blog/`）。新建工作室时，地址不能再取名 `blog`，否则这个工作室的公开页面会被博客挡住、打不开。
- 现有的工作室都不受影响：没有任何一家用这个地址。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.4 — 关于余额，页面现在照实说

**只改文字，零迁移，产品行为不变。**

- 首页和使用手册以前说，余额是「每一笔流水之和」、「不能被改掉」、「每次变动都记录原因」。这三点都说过了头。
- 实际情况是：余额的每一次变动都单独记一笔，带操作人、时间、金额和变动后余额；你可以在学员档案里手动校准余额，校准同样记成一笔，并标明是校准；系统目前不会要求你填写原因。页面现在就这样写。

工作室这边无需操作。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.3 — 数据库自己守住工作室之间的边界

**含一次数据库迁移，不改任何数据；你这边看到的界面和行为都没有变化。**

- 每个工作室的数据本来就只在自己的范围内读写，这由系统的每一条操作检查。现在数据库本身也会拒绝一条记录指向另一个工作室的记录，多了一道不依赖程序的保护。
- 迁移前我们在生产数据上核对过：没有任何一条现有记录违反这条规则，所以迁移不需要修改任何数据。
- 迁移前做了一次完整备份。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.2 — 输入检查更严格

**零迁移，正常使用时你看不到任何变化。**

- 课时、充值金额、课包价格和学员期初余额，现在只接受正常的数字；不是数字的输入会被拒绝，并提示原因，不会被存下来。
- 旧版 CMS 的照片上传只用于学员照片。
- 这是 2026-10-18 一次安全审查后的修复。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.1 — 起草费用的内部估算更准确

**零迁移，你这边看到的界面和行为都没有变化。**

- 每次 AI 起草，系统都会在操作记录里记下用量和估算费用。估算以前漏了一项「缓存写入」，每五分钟内的第一次起草会少估约 0.0001 美元。现在算进去了。
- 这只影响我们内部的记账；起草包含在订阅内，不向你另外收费。

**验收证据**：`docs/HANDOFF_LATEST.md`。

## v10.22.0 — 用 AI 起草消息：只起草，由你确认后自己发

**零迁移，不改任何数据。这项功能默认关闭。**

- **它做什么。** 打开后，成长报告评语、工作台的例外（课时快用完、排了课连续没来、补课额度快到期）、逾期发票和待处理的约课申请旁边会出现「起草」按钮。Claude 按系统里的事实写一段草稿，员工修改后，复制或用自己的邮件、短信应用发出去。**系统不会替你发送任何消息。**
- **它怎么防止出错。** 草稿旁边列出它用到的事实；它缺少的事实会写出来，而不是编一个；草稿里与你的记录对不上的数字或日期会被标出来。员工可以写一句「想说的要点」，草稿会围绕这句话写。
- **谁能打开。** 只有店主，在「系统设置 → AI 起草」里。打开即表示你已告知家长：起草时，学员的名（不含姓）、与这条消息有关的数字和日期、课堂笔记和员工写的要点，会交给 Anthropic 的 Claude 处理，处理可能在澳大利亚以外。电话、邮箱和住址不会发送。详见隐私政策第十一节。
- **费用。** 包含在订阅内。每个工作室每月可起草 300 次。
- **何时能用。** 托管服务这边的起草服务开通后，设置页会显示可以使用；在那之前，设置页会说明尚未开通。

**验收证据**：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`（追加各节）；评测记录 `docs/design/Claude_Drafting_Eval_2026-10-14.md`。

## v10.21.1 — 「长期没来」改为「排了课连续 3 次没来」

**零迁移，不改任何数据。**

- 工作台上「长期没来」那一行，以前列的是「有余额但超过 90 天没上课」的学员：要等三个月才提醒，还会把只是没排课的学员算进去。现在列的是**排了课、最近连续 3 次都没来**的学员，并写出连续几次、上次哪天来的。
- 算「排了课」时，学期假期、班次停课、名单里单独取消的那天、工作室取消的一对一课都不算缺席；家长自己取消的一对一课算没来。今天的课不算，因为可能还没签到。
- 如果你的工作室不记签到，这一行不会出现：没有签到记录时，每个学员看起来都像没来。
- 按天数找学员的方式仍在学员列表的筛选里。

工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`（追加一节）。

## v10.21.0 — 家庭日历订阅能用了；工作台只列例外；约课申请保留空位

**两个数据库迁移（0048、0049），都只加东西，不改已有数据。**

- **家庭日历订阅。** v10.0.0 的版本记录说家长可以订阅孩子的课表，但后台一直没有发放链接的地方，订阅地址也查不到任何订阅；即使查到，课也会晚一天，补课不会出现。现在三处都修好了。在学员档案的「专区」页生成订阅链接，交给家长；链接只显示一次，可以随时停用。手机日历按自己的节奏刷新，当天的临时变动仍要另外通知。
- **工作台只列例外。** 「今日待办」和「需要注意」合成一张清单：等回复的报名和约课、未付清的发票、课时快用完的学员、长期没来的学员、14 天内到期的补课额度、过了周期还没写的成长报告，最后是生日。没有事的时候它说「今天没有需要处理的事」。
- **约课申请保留空位。** 家长在公开课表上提交约课申请时，如果还有空位，这个位置会为他保留 48 小时，等你确认；到期自动放回。满员的班照样收申请，只是不保留。同一个手机号同时只保留一个位置。时长在「系统设置 → 运营默认」里改，可以关掉。批准时，别人的保留算占位。
- 生成订阅链接现在需要能修改学员资料的权限（以前只要能查看）。

工作室这边无需操作；想用订阅和保留名额，按上面的位置打开即可。

**验收证据**：`docs/handoff/claude/2026-10-14-calendar-feed-dashboard-holds.md`。

## v10.20.10 — 谁会读助手没答上的提问

**只加了一句话，不改任何数据。**

- **隐私政策第十节。** 我们自己页面上的助手答不上某个提问时，PWE 的人会读那个提问，用来把页面没写清楚的地方补上。政策此前写了保存什么、保留多久，现在也写明了谁会读。这些提问和对话保存在同一处，同样在 90 天后删除。
- 这说的是我们自己页面的访客，不涉及工作室保存在产品里的记录。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-10-assist-followups.md`。

## v10.20.9 — 两句话写得更准确

**只改文字，不改任何数据。**

- **备份副本在哪里。** 服务常见问题和隐私政策此前写的是加密备份副本「没有限定在澳大利亚境内」。它实际存放在 Cloudflare 的大洋洲区域，页面现在照实写了，并写明大洋洲的范围比澳大利亚大，所以不把这份副本说成保存在澳大利亚境内。
- **隐私政策第十节。** 补全了 Anthropic 在 30 天内删除助手内容的两个例外：被它判定为违反使用政策的内容，以及法律要求它保留的内容。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-10-assist-followups.md`。

## v10.20.8 — 我们自己的页面上多了一个助手

**你工作室的数据和界面都没有变化。**

- **在哪里。** 产品页、定价页、使用手册和客户文件的角落里多了一个按钮，打开的是 AI 助手 PWE Assist。
- **它做什么。** 按这些页面上写的内容回答关于 PWE Studio 的问题，并注明每个回答出自哪一页。它可能出错，窗口里写明了这一点；同一个窗口里可以留言给真人。
- **它不在哪里。** 不在你工作室的官网上，不在报名流程里，不在后台里。它无法访问任何工作室的记录。
- **保存什么。** 见隐私政策第十节。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-10-assist-followups.md`。

## v10.20.7 — 更正服务运行的位置；联系表单可以直接发送

**这一版没有改动你工作室的任何数据。**

- **一处更正。** 服务已于 2026 年 9 月 17 日从 AWS 悉尼迁到 Oracle Cloud 墨尔本。在这一版之前，产品页、服务常见问题、隐私政策和服务条款仍然写着悉尼。现在它们写的是数据实际所在：墨尔本的一台主机。
- **备份怎么做，以及哪里还不够。** 数据库每晚备份，媒体每月备份；每份备份先在主机上加密，再存放到主机之外。同时写明三处不足：媒体是每月而不是每晚备份；加密的异地副本没有限定在澳大利亚境内；备份失败时没有自动告警。
- **联系表单会发送了。** 产品页底部的表单现在直接把留言发给我们，我们以邮件回复。以前它只是打开你自己的邮件应用。表单会问姓名和邮箱，用于回复。页面没能发出时，它仍然提供改用你自己的邮件或信息应用，文字已经填好。
- **隐私政策新增第十节。** 说明你在我们自己的页面上留言、或使用页面上的助手 PWE Assist 时，保存什么、谁能看到、保留多久。工作室自己的记录不会发给助手。
- **定价页** 对演示的描述改得和首页一致：是示例数据，不是真数据。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-10-assist-followups.md`。

## v10.20.6 — 把公开页的文字发布给访客助手读取

**你看得到的地方没有变化，工作室的数据没有被碰。**

- **四个只读地址。** `/studio/assist/` 下新增四个地址，发布我们自己公开页上的文字：产品介绍、定价、使用手册、服务常见问题、支持政策。隐私政策、服务条款和版本记录只给出标题和地址，不转述正文。
- **给谁读。** 给 pwestudio.online 上的访客助手 PWE Assist，让它按你也读得到的原话回答关于 PWE Studio 的问题。助手目前还没有出现在这些页面上。
- **价格只有一个来源。** 其中的套餐价格和限额取自产品实际执行的套餐表，和定价页是同一次读取。后台改价之后，这份文字随之更新，不需要发版。
- **不读什么。** 不读取任何工作室、学员或家庭的记录。唯一的数据库读取是定价页已经公开的套餐表。
- **出错时不给半份。** 套餐读不到、某一页打不开、或首页上关于 Let’s Paint Studio 的那句说明找不到时，四个地址一起停止提供。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-09-assist-knowledge.md`。

## v10.20.5 — 英文界面补上上一版漏掉的几处

**只改文字和截图，不改任何数据。**

- **设置页的英文。** 上一版之后，英文界面下「团队与权限」「运营默认」两个分区仍有一半是中文，上传作品的表单也是。原因在我们自己的检查：它漏读了一段源码，所以这些地方一直没被查到。检查已修，漏掉的四十多句已补。
- **你写的备注不会再被改动。** 上一版有一条翻译规则太宽：英文界面下，含「…的作品」的跟进备注会被改写一小段（只影响显示，存下来的内容没有变）。现在租户自己写的文字原样显示。
- **排课页** 的月份标题英文下此前是 `2026 10 月`，现在是 `Oct 2026`；日期格的读屏标签现在整句是英文。
- **学员档案** 的作品集标题英文下此前是 `Work集`，现在是 `Portfolio`。
- **使用手册** 重拍了受影响的 8 张截图。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-09-english-coverage-and-noun-rulings.md`「第三批」一节。

## v10.20.4 — 英文界面读起来是英文，公开页用你这一行的词

**只改文字和截图，不改任何数据。**

- **CMS 的英文补齐了。** 上一版修的是充值页；这一版把其余页面也过了一遍。英文界面下，此前有五百多句界面文字仍是中文，现在是英文——包括充值和退款前的确认框，那是最不该看不懂的一句。
- **程序拼出来的句子也是英文。** 「Holly 签到 ✓ 剩余 3 课时」这类带名字和数字的提示，此前无论如何都显示中文。
- **`1 credit`。** 充值页的课包快选按钮此前写成 `1credits`。
- **公开页用你这一行的词。** 展示页和报名页此前把「作品」写死了；琴行现在看到的是「曲目」，其他行业各用各的词。美术工作室看到的内容不变，只有展示页的数量从「13 件公开作品」改为「共 13 项」。
- **Studio Admin** 的「经营洞察」分组改名为「数据分析 / Analytics」：里面放的是官网访问数据，不是经营数字。
- **英文导航** 的 `Recharge & refunds` 改为 `Top-up & refunds`，和页面里的用词一致。
- **使用手册** 的 48 张截图全部重拍。

仍然保持中文的：你自己录入的课程名、课包名和备注；发给家长的话术（按你工作室的语言写）；导出的 CSV 表头。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-09-english-coverage-and-noun-rulings.md`。

## v10.20.3 — 一件事一个词，充值页的英文补齐

**只改用词，不改任何数据。**

- **一件事一个词。** 预付课时的包叫「课包 / credit pack」，单位叫「课时 / credit」，对外的站点叫「官网 / website」。CMS、Studio Admin、平台控制台和使用手册都按这三个词改了。
- **充值页的英文。** 英文界面下，退款分页此前有一半是中文，提交按钮也是；现在整页是英文。
- **`1 credit`。** 只含一个课时的课包此前写成 `1 credits`。
- **使用手册** 的充值页截图中英文各重拍一张。

零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-10-09-v10.20.3-topup-english.md`。

## v10.20.2 — CMS 的英文模式回来了

**对使用者可见的部分**

自 v10.16.0 起，CMS 没有英文模式，也没有语言切换。原因是词典里少了一个逗号，
整份词典加载失败，所有页面退回中文。本版补回逗号，并新增回归测试：每次发布都在
node 里实际运行 CMS 与 Studio Admin 两份词典，要求它们完成加载并能翻译已知词条。

上传现在拒绝文件名里含 `..` 的文件。这类文件此前也不会按原名存储（存储路径只用
媒体编号），现在从入口直接挡住，不再依赖上传解析器保留路径分隔符。

**幕后**

- 自动发布检查（CI gate）自 2026-10-07 起变红：依赖库 werkzeug 3.1.9 改变了上传
  文件名里反斜杠的解析。测试已改为在 3.1.8 与 3.1.9 下都成立，开发依赖加了上界。
  生产镜像使用锁定版本，不受影响。
- 内部操作文档统一采用 STE-lite v1 写作规范与文档术语表。

**零迁移，数据无变化，工作室这边无需操作。**

**部署状态**：已于 2026-10-08 部署到 `pwestudio.online`（commit `dc15be4`），线上报 `appVersion=10.20.2`。

**验收证据**：`docs/handoff/claude/2026-10-08-v10.20.2-cms-dictionary.md`。

## v10.20.1 — 为新主机补上带守卫的发布路径

**只改基础设施，产品没有任何变化。**

生产环境已于 2026-09-17 迁到新硬件。本版为它补上带守卫的发布路径：一次部署必须
先证明它连的就是工作室官网实际运行的那台机器（在改动任何东西**之前**），之后还必须
证明线上确实在跑刚发布的版本。旧机器仍保留作回滚用，而它仍在运行——这正是守卫要
防的那件事：对着旧机器部署会全程「成功」，却不改变任何人看到的东西。

**零迁移，零运行时代码改动，工作室这边无需操作。**

**验收证据**：`docs/handoff/claude/2026-09-17-oracle-deploy-path.md`。

## v10.20.0 — 安静一点的后台：一页一个主操作，一个数字只说一遍

**对使用者可见的部分**

- **学员卡片的三个动作分了主次。** 打开档案在前，充值与排课在后。此前一整列十二个
  同等急迫的实心按钮，最响的那个还是「把人加进今天的排课」——而你来这一页通常是为了
  **找人**。
- **签到名单保留每行的签到键**（人来一个按一个就是这件事本身），而会把所有人一起签掉
  的批量签到不再压着它们喊。
- **「待上课」只在不是常态时才出现。** 于是签一个人进去，那一行看得见地变了；课时不足
  成了名单里唯一的记号。
- **一个数字只说一遍。** 今天的人数过去在工作台印三遍、学员总数印两遍；课表的列表标题
  也不再重复它正上方的日期。
- **后台不再有任何小于 11px 的文字。** 课时徽章会告诉读屏软件它数的是什么。
- **侧栏那个绿色「已连接」删掉了**——它没接任何状态，断线了照样说已连接。顶栏那个是
  真的，留着。
- **平台控制台**：租户表不再把与上方标签一模一样的订阅状态再印一遍；页头的 Refresh
  不再是全页最响的控件。
- **客户发布说明页在手机上不再横向滚动。**

**不改任何数据。** 零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-09-12-back-office-hierarchy.md`。

## v10.19.0 — 像样的错误页、一个联系邮箱、一个真能发出去的咨询表单

**对使用者可见的部分**

- **输错地址给的是一页说明，不是一行 JSON。** 双语，按地址决定语序，写清楚工作室的
  公开地址长什么样，并给出回首页与看手册两个去处。程序读的接口仍然返回 JSON。
- **一个对外邮箱。** 隐私政策、服务条款、支持政策统一为 `info@pwestudio.site`。
  此前三份文件用的是一个私人 Gmail，`/pricing.md` 又是第三个地址，而那个域名没有
  收信记录。
- **咨询表单现在会填收件人。** 两个按钮此前打开的都是一封没有收件人的空邮件；中文
  内容稍长时更是什么都不弹（邮件地址栏有长度上限，中文编码后一个字占九个字符）。
  现在会量出来再截断，并在正文里说明截断了。
- **工作室官网在脚本出错时也能读。** 此前一处报错会让整页几乎全部不显示。
- **无障碍**：手册的步骤编号与搜索高亮、两个控制台的二十处状态文字与六处悬停状态、
  三处缺失的键盘焦点框、次级按钮的描边，都达到文字与控件的对比度标准；「减少动态」
  下 CMS 的「连接中」指示又能动了；毛玻璃界面在「降低透明度」下有实底兜底。
- **产品站**：主按钮改为墨色，琥珀色只保留在收尾的联系区一处，推荐套餐带上主按钮。
  定价页的价格只来自套餐表。

**不改任何数据。** 零迁移，工作室这边无需操作。

**验收证据**：`docs/handoff/claude/2026-09-12-brand-realignment-r1.md`。

## v10.18.0 — 产品首页搬到 /studio，公司官网接管根地址

状态：**源码候选，未发布**（分支 `release/10.18.0-pwe-house`）。验收证据将在部署后
写进 `docs/HANDOFF_LATEST.md` 的四层身份表；本轮记录见
`docs/handoff/claude/2026-09-11-pwe-house.md`。

PWE Studio 现在是 PWE · 天域 旗下的 SaaS 产品线，公司官网接管 `pwestudio.online`
的根。本版是那次切换的前置，不改任何图标、图片、数据模型、权限或 API，零迁移。

**你会看见的**

- **产品首页在 `/studio`**（中文 `/zh/studio/`）。canonical、hreflang、og:url、语言
  切换、`sitemap.xml`、`llms.txt` 的 Home 全部指向它；`/studio/llms.txt` 与
  `/llms.txt` 内容相同。`/` 与 `/zh/` 本版仍渲染产品首页，上线后由 nginx 交给官网。
- **工作室网址标识多了一批保留名。** 官网栏目（`production`、`work`、`tools`、
  `labs`、`about`、`services`、`contact`、`ai`）和产品自己的根页面（`studio`、
  `pricing`、`manual`、`customer-resources`、`assets` 等）不再能建成租户；现有租户
  地址不受影响。
- **加到手机主屏的应用不再以 `/` 起步。** 平台 manifest 起点改为 `/platform-admin`，
  学员门户根 manifest 改为 `/studio`；租户 CMS 壳直接链接自己的
  `/<slug>/manifest-cms.json`。`sw.js` 升了缓存版本，已安装客户端下次打开即刷新。
- **页脚署名。** 工作室官网、报名页、CMS、Studio Admin、设密码页改为
  `Powered by PWE`；产品站、定价页、平台控制台改为 `PWE · 天域出品` 并链到 `/`。
- `robots.txt` 多一行 `Sitemap: https://pwestudio.online/sitemap-pwe.xml`（官网自己的
  站点地图）。

**顺手修的**

- 定价页的语言切换原本指向首页的另一种语言（`/zh/`、`/`），改为 `/zh/pricing`、
  `/pricing`；跳过链接原本跨页到 `/#main`，改为页内 `#main`。

## v10.17.0 — 收口清单上的四条，和它们底下的六个缺陷

验收证据见 `docs/HANDOFF_LATEST.md` 的四层身份表；方案与实测记录见
`docs/design/Consolidated_Improvement_Plan_2026-09-06.md` 附录 D。

这一版做的是 v10.16.0 明写「留到下一轮」的四件事。做的时候发现其中两件的病因
和记录的不一样，而顺着它们又挖出四个没人记过的缺陷 —— 三个在门禁自己身上。

**你会看见的**

- **学员注册页快了。** `/_legacy/register` 曾经在打开时下载一个 451KB 的 CSS
  编译器并在浏览器里现场编译；现在是一份 17KB 的静态样式表。**外观逐像素不变**
  —— 改动前后比对了 166 个元素的 21 个计算属性，零差异。
- **发给家长的成长报告，图标终于画出来了。** 那五个图标此前是一段被误当成组件
  写进 HTML 的标记，浏览器画零像素，还会把按钮上的文字吞进去。同一段里四句本该
  跟着报告语言走的文案（复制寄语、打印、已复制、暂无作品记录）从来没接上，英文
  工作室发出去的报告夹着中文 —— 现在整份报告只说一种语言。
- **侧栏里的状态文字看得清了。** 绿色和红色的状态标签此前在侧栏和课程帮助卡里
  对比度只有 2.75:1 和 3.74:1（正文里是 7.41 和 10.48）。现在是 8.50 和 12.02。

**内部**

- 本机发布门禁从「红了十一个版本」变成全绿：它此前用超级用户跑应用侧检查，而
  超级用户绕过行级安全，那两条租户隔离测试永远不可能通过。
- 浏览器回归矩阵不再把「没检查」报成「0 失败」；生产实测 416 条断言、
  12/13 个页面。
- `npm ci` 修好了（v10.16.0 起锁文件与 package.json 不同步）。发出去的字节没有
  问题，坏的是可复现性。

## v10.16.0 — 两份审计的交叉核实，与它们都没找到的那一条

验收证据见 `docs/HANDOFF_LATEST.md` 的四层身份表，方案与实测记录见
`docs/design/Consolidated_Improvement_Plan_2026-09-06.md`。

这一版从两份同日、方法不同的独立审计开始，逐条核实之后修的东西。

**最重要的一条，两份审计都没有发现：** 「一对一循环课与补课额度」里点「安排补课」，
会把家长owed的那次补课额度不可逆地消耗掉、**不在课表上排出任何一节课**，并弹出
绿色的「补课已登记」。家长按约定日期来了，这节课不在任何人的名单上。现在这两件事
是一个事务的两半，排不出课就不会扣额度。

**其它会影响到你每天工作的修复：**

- 点「已联系」不再清空已经设好的下次跟进时间。待处理页现在是一个可以按
  「今天需跟进 / 未联系 / 已约试听」筛选、按姓名手机号搜索的队列，到期的排在前面。
- 结算后点「查看发票」会打开那张发票，而不是一个显示「还没有发票」的空账本。
- 手机上的「网站与品牌」终于可以编辑：编辑区曾经被预览挤到只剩 2px 宽。
- CMS 出现程序错误时会显示一张说明卡片和一个返回工作台的按钮，而不是一片空白；
  登录过期不再把你填到一半的内容清掉，改为原地重新登录。
- 经营月报的营收、签到与新生数改为在服务端全量计算 —— 之前它只统计最近 500 条
  记录，对忙碌的工作室来说这意味着「近六个月」实际只覆盖了最近两三周。
- 手机底部导航终于有图标；工作台上同一个去处不再出现两三次；全新工作室会看到一张
  四步开通清单，做完自动消失。
- 后台首次打开时会跟随浏览器语言，不再一律中文；涉及金额与不可撤销操作的提示
  补齐了英文。
- 官网在部分内容加载不出来时，只显示一条会自动重试的提示，而不是五条盖住首屏的
  英文报错；从课程卡片点报名，表单会记得你问的是哪门课。
- CMS 打开速度：浏览器不再需要先下载并运行一个 451KB 的样式编译器。

**顺带修好的一处老问题：** 后台所有弹窗自 v8.4.2 起都没有背景遮罩层，现在有了。

## v10.15.0 — 后台不再层层堆叠，官网多了三层材质

（这一节是 v10.16.0 发布时补写的：上一轮的骨架未填就发布了，
这里按当时的实测事实补齐，未改动任何已发生的事实。）

- 工作台四条同类提醒条合并成一个「需要注意」区，`最近操作` 改为一行入口：
  落地页桌面高度 −43%、手机 −46%。
- 课程安排分成「今日签到 / 排课设置」两个标签；对老师与助教，可见按钮从 55 降到
  26。新增整月展开，与派生的「未签到」状态。
- 设置页在 375px 手机上七个分区全部可见（此前后四个被裁到视口外）。
- 官网深色带加了纸纹、课程卡片加了分类水印、长页面顶部加了一条阅读进度线；
  首屏轮廓形状跟随工作室的视觉风格。

Current product boundary: v10.14.0. Entries below are chronological and state
what was true for that release; an older entry saying “Preview” does not
override the current Xero Beta one-way transport described in
`Integration_Boundaries.md`.

## v10.14.0 — 产品首页成为一个相连的工作室系统

产品首页围绕 **Living Studio System** 重建：品牌门户、快速报名、运营 CMS、
品牌工作台不再只是四张功能卡，而是围绕同一个工作室核心相连的四个界面。

页面仍以语义 HTML 为事实层，浅色 / 深色空间海报先显示；移动端与减弱动效路径
使用 Canvas，合适的桌面浏览器再加载自托管 Three.js。WebGL、脚本或网络失败时，
完整文案、CTA 与四个普通链接仍可使用。本版不改变租户主题、数据模型、权限或 API。

## v10.13.0 — 前台可以签到，助教的权限收窄了，排课页先给你看名单

**前台现在可以签到扣课时。** 前台本来就能给学员充值、手工调整余额，却不能做
最轻的那一件——学员站在柜台前签到。这不是安全设计，是漏的：每一笔课时变动都
记名记时，能改余额的人挡在签到之外只会让人绕道去手工改数字，而手工改数字比
签到更难查。退款仍然只属于 Owner / Manager。

**「Staff」改名「助教」，权限收成老师的真子集。** 原来的 staff 能改学员档案、
能看能改课时余额、能审报名、能看账单——比老师权限还大。现在助教能做的每一件事
老师都能做，老师比助教多的只有两项：写学习报告、看自己的课酬。**如果你把某人
设成了 Staff 并指望他改学员档案或调课时，请按职责改成经理或前台。**

**课程安排页先给你看今天上课的人。** 以前一打开这一页，先看到的是「添加学员」
表单、班组模板、固定课表，学员名单被挤到屏幕外——桌面上一行都看不见，手机上
在屏幕下方 280 像素处。现在名单紧跟在日期和当日概览之后；添加学员、班组模板
移到名单**下面**，一对一循环课与固定课表移到页尾。桌面首屏现在能看到五行学员。

**请假规则改成只有 Owner / Manager 能动。** 「一对一循环课」里的请假规则决定
临时请假老师照不照付课酬、工作室停课家长照不照付费——它是课酬和账单的口径，
不是排课操作。此前它和「排一节课」共用同一把钥匙（`scheduling:write`），
前台也持有；只是前台没有任何一页能走到那张表单，所以从没出过事。这一版给了
前台课程安排页，那条路就通了，因此把它拆成单独的权限。前台仍然能约课、能改
时间、能开一对一循环课，只是看得到、改不了请假规则。

**手工改课时现在看得到是谁改的。** 账本一直记着操作人，但操作日志的查询从来
没把这一列读出来——于是签到和手工调整在日志里都是无名的。现在两者都显示
「操作人」。

其它修正：

- **复制日报的标题跟着你选的日期走**。以前不管选哪天都写「今日上课」，粘进
  群里没人看得出说的是哪一天。
- **「保存当前为模板」不再漏掉固定课表排进来的学员**。以前它只存手工加进去的
  人，所以在一个学员全部来自固定班次的日子里，它会说「当前日期没有排课可保存」
  ——尽管屏幕上明明列着十个人。
- **「转为每周班次」不再像是没反应**。它打开的编辑器在折叠着的「固定课表」里，
  现在会自动展开并滚动过去。
- **手机上的「当日操作」菜单点完会关**，不再盖住刚刚改过的那一行。
- **修改学员余额会记名**。以前在学员档案里直接改课时余额，账本上留下的那一笔
  没有操作人，操作日志里也没有对应记录；签到扣课时则一直是记名的。现在两条路
  都记名、都进日志。两条路都保留——签到用于上课，手动调整用于补录和更正。
- **工作台的生日提醒不再漏掉跨年的那一周**。12 月底看未来 14 天，1 月初过生日
  的学员整周不出现。

Acceptance evidence: `docs/handoff/claude/2026-08-23-two-page-refactor-and-roles.md`.

## v10.12.3 — 修复：CMS 登录与家长预约（自 v10.11.0 起）

- **CMS 登录失败**：v10.11.0 的一次内部代码整理改动了一个模块引用，登录接口
  因此对**所有工作室**返回「找不到」。已登录的浏览器会话不受影响，所以直到
  会话过期、需要重新登录时才会遇到。**已修复。**
- **公开课程表的预约表单提交报错**：同一次改动导致家长在公开课程表上点「预约」
  提交时报服务器错误。**已修复。**
- 登录框此前只显示内部错误代码（例如 `not_found`），现在显示可读的说明。

给两条路径都补了自动检查，同类改动不会再无声通过。

## v10.12.2 — 记过结算的样板工作室可以重置了

- 样板演示工作室一旦真的记过一次结算（在「充值与退款」里把课时挂到某笔收款上），
  「重置演示租户」就会失败并回滚，而且此后永远失败。原因是重置漏清了两张引用
  收款记录的表。两张都已补上。此项只影响样板演示工作室，不影响任何真实工作室的数据。

## v10.12.1 — 签到不再悄悄扣课时，演示数据各归各家

- **批量签到会说清扣的是哪一天**：确认框以前固定写「今日」，读的却是你当前选中的
  日期 —— 排下周三的课时顺手点一下，扣的是那一天的课时。现在日期写在第一句。
- **未来日期的签到要当面确认**：为一节还没上的课扣课时，以前不会有任何提示。
  超出可签到范围的日期，按钮会变灰并说明原因。
- **「已签到」不再看错**：一间每月流水较多的工作室，四十多天前的签到记录会掉出
  界面读取的窗口，于是显示成「待上课」——再按一次批量签到就会重复扣课时。
  现在直接读那一天的考勤记录，没有这个窗口。
- **批量签到失败会说明原因**：以前只列出失败的学员姓名。
- **生日祝福用工作室自己的文案**：工作台的生日祝福（含一键发送的短信正文）此前
  写死了一句面向绘画教室的话术，音乐、舞蹈等工作室的家长会收到不合适的祝福。
  现在走「消息模板」设置里的生日模板。
- **开票信息由 Owner 维护**：此前经理也能填写开票主体表单，但保存时会被拒绝。
  现在经理看到的是只读视图，不会再填一遍白填。
- 样板演示工作室的数据修正：两间样板此前共用同一套开票主体与单据编号，学员年龄
  与所报课程的适龄范围对不上，生日集中在同一周。已各自独立并修正。

## v10.12.0 — 音乐行业样板工作室，以及演示重置的按租户分化

- **新增一间音乐样板工作室**：`music-studio-showcase`（知音音乐 Zhiyin Music，
  墨尔本 Glen Waverley）。中西乐器并行的教学结构——钢琴、小提琴、声乐与古筝、
  二胡、琵琶；一对一、四到六人的小组、乐理与考级、启蒙班与少年乐团。12 名学员、
  9 门课程、7 个公开班次、完整的账务与学习报告，全部为虚构的合成数据。
  面向音乐培训机构演示时可直接使用，不必再拿绘画工作室的样板去讲乐器教学。
- **样板工作室现在按「行业内容包」生成**：演示数据的生成器过去只认识一间绘画
  工作室——房间名、付款人、发票行、学习报告的措辞都写死在生成器里。现在这些都
  属于各自的行业包，新增一个行业是新增一个内容文件，不需要改动生成器。绘画
  样板的输出逐字未变。
- **「重置演示租户」按钮修正**：平台管理里的重置按钮此前无论在哪个演示租户上
  按下，都会重建绘画样板——审计记录写的却是被按下的那一个。现在由租户决定重建
  哪一份内容，没有内容包认领的租户一律拒绝重置，确认短语也各自点名自己的租户。
- **各样板的凭据文件分开存放**：两间样板工作室此前会把交接凭据写进同一个文件，
  后重置的一间会覆盖先前那一间。

## v10.11.1 — 演示站点文案纠正、集成页 Beta 标记与运维加固

- **演示站点不再声称「数据每晚重置」**：四个公开页（门户 / 作品集 / 报名 / 课表）
  的页脚一直写着数据每晚自动重置，但那个定时器从未存在——演示数据一直是由运营
  手动重置的。措辞改为「数据由运营手动重置」，与实际做法一致。
- **集成页标记 Beta**：Xero 单向推送正在用一个完整结算月的真实账目验证，页面
  现在明说这一点，并提示期间照常核对 Xero 里的单据。
- **两处中英标签对齐**：同一组双语字段的中文半边与英文半边此前译法不一致
  （小标题/眉标题、简介/正文），已统一。
- **控制台冒烟进入发布门禁**：两个管理控制台的浏览器冒烟检查现在由发布门禁自动
  运行（自起实例；无 Chrome 时显式跳过而非静默略过）。
- **运维加固**：数据库备份的口令不再经命令行传递（此前在主机进程列表里可见）；
  线上 nginx 配置收编进仓库作为基准，连同一处此前仓库毫无记录的站点配置片段。

## v10.11.0 — 代码结构大重构：拆单体、合重复，行为零变化

面向未来维护性的一轮纯重构，对外行为与界面完全不变，全部改动经机器等价验证：

- **后端 API 单体拆分**：15,926 行的 api_v1.py 按业务域拆为 13 个文件的包
  （公开页 / 认证 / 学员 / 排课 / 账务 / 教学 / Xero / 媒体 / 租户 / 平台等），
  拆分前后 191 条路由逐条机器比对全等、394 个顶层符号 AST 指纹全等。
- **CMS 前端拆分**：7,606 行的单组件应用拆出 7 个面板文件与通用组件库
  （工作台 / 排课 / 学员 / 充值 / 报表 / 作品 / 学员档案弹窗），
  用 48 张手册截图流水线逐屏实拍验证渲染无变化。
- **中英切换引擎合一**：CMS 与两个控制台此前各带一份同构的翻译引擎，同类缺陷
  修过两轮。现在只有一个引擎（词典仍各自维护），并新增门禁：词典重复键直接红
  ——首跑即抓出 52 个存量重复键并已清理（保持线上渲染不变）。引擎按约定
  fail-open：万一异常，页面保持原文可用，绝不白屏。
- **密码哈希合一**：两份 PBKDF2 实现收敛为一份，两种历史遗留格式均可验证并
  自动升级；回归测试先行。
- **控制台脚本外置 + 浏览器冒烟**：两个控制台约 4,200 行内联脚本各自外置为
  版本化资产（页面瘦身为纯标记），并新增真浏览器冒烟检查（零 JS 错误、登录
  错误提示必须渲染）。冒烟首跑即抓出一个真实缺陷：工作室管理台登录失败时
  只有 3 秒气泡、无持久错误提示（平台控制台一直是对的）——已修复对齐。

验证：完整 pytest 2,817 项通过；三界面真浏览器实测（语言切换双向、跨界面记忆）；
两台控制台冒烟全绿。

## v10.10.3 — 同号冲突守卫：绝不覆盖账本里别人的单据

X4 真账本接入现场发现：Xero 的创建接口按单号 upsert——推送一张 INV-0001 到已有
同号发票的组织，Xero 会**更新那张现存发票**（可能是别的系统的、可能已付款）。
真实账本里已有多年的 INV-#### 序列，这不是理论风险。本版本在创建路径先按单号
查询目标组织：号已存在且不属于本工作室的推送记录 → 立即死信并给出可操作的原因
（为工作室配置独立单号前缀，或连接专用组织），绝不静默改写。配套地，真租户的
单号序列已改用独立前缀（LPS-INV- / LPS-CN-），与账本旧序列永不相撞。

## v10.10.2 — 多组织时连接选对组织（X4 前置）

同一个 Xero 用户可以为不同工作室授权不同组织（演示账套 + 真实账套）。此前回调
取 `/connections` 列表的第一行——单组织时代恒正确，多组织并存后取到哪个取决于
Xero 的排序。现在按**本次授权事件**精确匹配（access token 的
`authentication_event_id` ↔ 连接行的 `authEventId`），点了哪个组织的 Allow 就连
哪个组织；无法匹配时回退到最新的连接（最近一次人的决定），绝不静默取第一行。

## v10.10.1 — 「开启推送」过闸修复

v10.10.0 生产验收走到最后一步「开启推送」时发现：合闸用的 upsert 在 PostgreSQL 下
必然触发 0037 的门约束——INSERT 候选行（推送开、前置条件全空）会先于 ON CONFLICT
被 CHECK 评估，即使实际会走 UPDATE 分支。此路径在 transport 关闭的时代不可达，
首次真实过闸即暴露。修复：合闸改为纯 UPDATE（前置条件本就存在于行内，gate 校验
刚刚读过它们）；暂停推送路径不变。新增回归测试用真实服务函数走完整向导后合闸。

## v10.10.0 — Xero 单向推送（X3）：队列、对账与向导闭环

Xero 从「只连接」变为可用的单向推送。已开具的发票、贷记单与收款按队列推入工作室
自己的 Xero 组织：金额按本地分值原样推送（不让 Xero 重算税）、以本地单号入账、
收款按分配拆到对应发票。推送前必须走完向导四步——连接组织、会计确认科目与税率映射
（tuition 与 bank 必填；lesson/manual 行按 tuition 科目入账）、对 Demo Company
完成一次真实试跑（推送全部积压单据并逐张读回对账，0 差异才算过）、回答「是否已有
其他通道在同步」。开关未开时不发送任何数据；暂停推送不影响连接、映射与历史记录。

失败的推送带 Xero 原文原因列在集成页，修好映射后一键重放（沿用同一幂等键，不会在
Xero 产生第二张）；429/服务不可用自动退避重试。队列由服务器每 5 分钟自动处理，
集成页也可「立即推送」与「逐张对账」。方向严格单向：不做双向同步，不从 Xero 回改
任何本地单据；退款与已推送后的收款释放暂不同步（会在对账报告中显形）。

验证：新增 12 项 transport 测试（金额精确性、幂等、依赖排序、失败分类、换组织重推、
对账）；完整 pytest 2857 通过；生产验收对 Xero Demo Company (AU) 完成（证据见最新
handoff）。

## v10.9.4 — Xero 首个成功连接：scope 终稿

v10.9.3 的 scope 集在授权页仍被拒（`access_denied: Requested wrong apps scopes`）。
线上逐组二分定位：`app.connections` 与 `accounting.settings.read` 虽出现在应用
配置清单里，但 authorize 端点对本类应用不放行；其余全部可用。本版本把 scope 定稿为
`openid profile email accounting.invoices accounting.payments accounting.contacts
offline_access`——组织查询实测无需 `app.connections`，推送所需权限一次授权到位。

验收（2026-08-19，Xero Demo Company (AU)）：连接 ✔（授权→回调→卡片显示
「已连接 Xero · Demo Company (AU)」，组织名来自 /connections）；取消分支 ✔；
令牌自愈 ✔（refresh-check 200，状态保持已连接）；断开→重新连接随本版本收口。

## v10.9.3 — Xero 授权按新版 scope 规范接入 + 界面语言纯净度修复

Xero：2026 年 3 月之后在 Xero 创建的应用只接受新版细粒度 scope，旧的宽 scope
`accounting.transactions` 会在授权页直接被拒（invalid_scope）。连接流程改为请求
细粒度最小集（invoices、payments、contacts、settings 只读、connections），一次授权
覆盖后续单据推送所需权限，届时无需重新授权。连接本身仍不推送任何单据数据。

界面：CMS 英文界面与两个管理控制台（Studio Admin / Super Admin）修复三类同源缺陷
——量词短语整句渲染（不再出现 `(12 )` 之类碎片）、字典重复键互相覆盖、翻译观察器
不监听属性导致 placeholder/title 只翻译一次。报名表字段类型下拉不再把枚举当标签。

对齐：套餐学员上限迁移 `0046` 使各环境与线上一致（50/250/500）；在线手册 48 张截图
按 v10.9.2 单一基线整套重拍，路演材料同步。

验证：Xero OAuth 7 项测试通过；完整 pytest + 真 Postgres 验证随发布链执行；
连接演练对 Xero Demo Company 完成（证据见最新 handoff）。

## v10.9.1 — Xero 环境透传修复

v10.9.0 的集成页在服务器已写好凭据的情况下仍显示「未配置」：容器环境块是 allow-list，四个 XERO 变量没有列入 docker-compose.yml，值写进 production.env 也到不了进程。本版本只补这一处透传（凭据本身不动）。

## v10.9.0 — Xero 连接（X2）

工作室现在可以在「系统设置 → 集成」里连接自己的 Xero 组织：OAuth2 授权码 + PKCE 流程，令牌在服务器上加密存储，访问令牌到期自动续期，失效则显示「已过期，需要重新授权」而不是无声失败；可随时断开（同时向 Xero 撤销授权并清除本地令牌）。连接本身**不向 Xero 推送任何单据数据**——推送仍在后续阶段的门后。服务器凭据由运营方通过 `deploy/aws/set_xero_env.sh` 配置，密钥不进入代码库。建议先用 Xero Demo Company 完成连接演练。

验证：新增 7 项 OAuth 流程测试（PKCE verifier 不出服务器、令牌加密落库、握手一次性、刷新自愈、死令牌可见、未配置时诚实报错）；完整 pytest 2758 通过。

## v10.8.0 — 账务工作台、学员时间线与品牌/导航修复

财务方面：学员详情新增「学员时间线」，把报名、充值、扣课、发票、收款、贷记与成长报告合成一条只读流水；付款方新增「月结单」（期初/流水/期末，可打印）；发票可「记录提醒」（只入历史，不发送任何消息）；工作台新增应收卡片与低课时一键续费；报名审批在建档前给出疑似重复档案的显式选择（并入或新建，绝不自动合并）；开具发票前会检查开票信息完整度（名称、地址、ABN），缺失时拒绝并指引补齐。打印通道现在一次只打印所选单据（发票、贷记单、月结单互不串印）。

界面方面：公开页品牌区统一为「有 logo 只显示 logo、无 logo 显示完整店名」，语言切换后导航重新测量（不再出现整排省略号）；带锚点的链接冷加载后能正确定位；CMS 与 Studio Admin 在无权限时给出明确的权限说明而非误导性的连接错误，Studio Admin 载入失败时进入阻断态以防误存。租户隐私说明扩写为对齐澳大利亚隐私原则（APP）的十节详版（未成年人、存储与保留、披露、投诉渠道等），版本 2026-08-16。

本版本已提交、SaaS 与 Edition 归档包 checksum 验证、部署生产并完成浏览器验收；精确的运行时 commit、归档 hash、备份与深健康证据见最新 handoff。Xero 仍为 Preview（不发送数据）。

## v10.7.1 — invoice print repair and money-contract closure

This release is committed, packaged, pushed to `main`, deployed through the
guarded production controller, and browser-checked. Production reports
`appVersion=10.7.1`, `db=ok`, and `mode=saas`; exact source/package/backup
evidence is kept in `docs/HANDOFF_LATEST.md`.

The release completes the v10.7.1 repair checklist around tenant-scoped
credit-refund sources, stable credit-note tax-rate snapshots, payer review,
aggregate invoice drafts, accounting exports, and the customer-document print
fallback. In particular, the browser print CSS now keeps the issued
`InvoiceDocument` visible instead of hiding it behind the CMS root, and the
generated browser PDF title identifies the selected document (for example
`Tax Invoice · INV-0007`). Xero remains Preview-only; no OAuth, transport,
worker, or webhook is included.

## v10.7.0 — invoice operations and explicit credit settlement

This source candidate has passed the internal A–F checklist gates in the
working tree, including PostgreSQL-backed money/tenant checks and a real local
browser top-up/refund flow. It adds payer dual-entry resolution, issued
supplier/recipient snapshots, the shared InvoiceDocument DTO, audited summary
and line CSV exports, and print/save-as-PDF fallback after the portable PDF
renderer compatibility spike did not pass.

Credit top-ups that opt into billing now run as one idempotent transaction:
credit purchase, optional invoice, gross-to-net/tax split, optional payment,
allocation, bridge and audit either all commit or all roll back. Refunds require
an explicit purchase source and, when the full bridge and permissions exist,
create a credit note, payment refund, negative credit movement and legal bridge
in one transaction. Invoice detail now exposes the linked credit notes and
credited totals; CSV and print views therefore remain reconcilable.

Release evidence: commit `913c6f168052213535fbeae9da0197de9e655959` is on
`main`/`origin/main`; the SaaS and Edition packages were checksum-verified and
production `pwestudio.online` now reports `appVersion=10.7.0`, `db=ok`, six
tenants, zero unreadable themes and zero stale workspaces. The deployment
created PostgreSQL/volume backups and applied migration
`0043_invoice_and_credit_settlements.sql`. Xero OAuth/transport remains a
later Preview/Beta project.

## v10.6.4 candidate — money contracts, truthful integrations, and release gates

This is a source candidate prepared from the v10.6.3 baseline. It has not been
committed, packaged, pushed, or deployed; the verified SaaS and Edition packages
and production runtime remain v10.6.3.

The candidate makes invoice allocation explicit when a staff member records a
payment from an invoice detail view, rejects an invoice target from the wrong
account or tenant instead of silently falling back, and records payment/refund
amounts, balances, and the acting user in invoice history. The payment and
refund endpoints now reject unknown or contradictory fields rather than
accepting a field and doing something else.

Xero is labelled **Preview** until OAuth, outbound transport, and an observable
worker exist. Preview mappings and queues do not send data or create new push
jobs. The billing empty state now describes the capability that exists today:
staff create and review drafts before issuing them; no recurring invoice
generator is implied.

The candidate also adds clean-checkout and archive runtime smoke checks. Local
release evidence is PostgreSQL-backed: targeted contracts 140 passed with one
non-P0 skip, full pytest 2619 passed with seven skips, legacy smoke 73/73, and
tenant isolation 254/254. No migration was added or applied.

## v9.8.8 — truthful public surfaces and safe publish verification

Studio Admin now keeps the write result and the public verification result
separate. A successful save that is still waiting for `/brand`, `/showcase` or
`/timetable` to settle is shown as **Published, public pages still need
verification** rather than a false failure; the saved content stays clean and
the owner can retry verification from the same panel. Structured error codes
and bilingual copy replace the old raw verification warning.

The portal, standalone showcase, timetable and register page now share one
public-surface contract. Navigation and Footer entries require both owner intent
and real published content, while the Studio Admin preview shows the same
ready / unavailable states and next action. The light workbench rail uses the
information tint for selection, keeps the 1.618 editor/preview split, and
retains keyboard, focus, reduced-motion and 44px touch-target rules.

Public navigation checks consent revocation and timetable occurrences using the
same server-side rules as the destination pages, so an empty or stale link is
not advertised. No tenant records are deleted or migrated by this change.

### Deployment acceptance

Production is running `PWE-StudioSaaS-aws-9.8.8` from commit
`4b436e1e2df0717b7efb01d5e7d4021a6cc23860`. The SaaS package SHA-256 is
`1d6fc1760993864c681c8f9cb5e58eac303acdb65573ba98978181f226ee3da7`; the
Edition package SHA-256 is
`0a75bf66059da97dc91b450933bd2a44e48200b7dda17030b62baa22ec1cd3b6`.

The guarded switch created logical backup
`studiosaas_studiosaas_20260811T121335Z.dump` with its manifest and volume
archive `pwestudio-volumes-20260811T121336Z.tar.gz`; v9.8.7 remains available
as the rollback release. Deep health reports `appVersion=9.8.8`, `db=ok`,
`mode=saas`, six tenants, and `themes.unreadable=0`. Public route checks all
returned `200`. The live showcase API reports home `pageSize=6`, archive
`pageSize=12`, category filtering, and a valid empty page after the final
offset. The production browser check passed at 1280px and 375px with no
horizontal overflow; the lightbox opened `1 / 12` and closed cleanly. No fresh
application `Traceback`, `Exception`, `Fatal`, or `ERROR` entries were found
after deployment.

## v9.8.7 — ranked showcase archive and content-safe publishing

The public showcase now has one tenant-wide `featured_rank` order. Lower
numbers appear first, ranks `1–6` define the home-page preview, and an empty
rank keeps the work in the stable fallback order. The same order is used for
the independent `/<slug>/showcase` archive and its category-filtered views.

The home page loads at most six selected works. The archive loads twelve
matching works per page and continues with C-scheme offset pagination or the
visible “Load more / 加载更多” action, including when a category is selected.
Each work remains addressable through the shared navigation/footer shell, and
the lightbox supports keyboard focus, Escape, previous/next and reduced-motion
preferences.

Studio Admin can edit an optional rank (1–500) and shows the resulting home
order before publishing. Plan changes preserve all saved showcase records and
ranks; only the number of Active works eligible for public publication follows
the plan. The bilingual online manual, Studio Owner guide, and admin copy use
the same Starter / 入门版, Studio / 工作室版, and Growth / 成长版 terminology.

### Deployment acceptance

Production is running `PWE-StudioSaaS-aws-9.8.7` from deployable commit
`4e1894f12a31935701f3982757bd8fe0f441e0d0`. The SaaS package SHA-256 is
`8181b9324ef4f66297cacb9b9d440c4ecec458f34151d887965ff850c07392c1`; the
Edition package SHA-256 is
`16473b8d4ad17c57e3603cef34915aca00b6e8a2c87305b146240ce8d1d64403`.

Migration `0030_showcase_featured_rank.sql` applied during the guarded switch;
the pre-switch logical backup is
`studiosaas_studiosaas_20260811T083534Z.dump` with manifest and the volume
archive is `pwestudio-volumes-20260811T083535Z.tar.gz`. Deep health reports
`appVersion=9.8.7`, `db=ok`, `mode=saas`, six readable tenants and
`themes.unreadable=0`. Public route checks and the production 390×844 browser
acceptance passed: the archive renders 12 works without horizontal overflow,
the mobile menu is available, and the lightbox opens and closes correctly.

## v9.8.6 — online manual: timetable and booking

The bilingual online manual now has a dedicated chapter for the public
timetable at `/<slug>/timetable` and its optional booking request flow. It
explains the two independent publication switches, the 1–4 week display and
booking window, field visibility, teacher-name consent, and the rule that a
booking request does not reserve a seat before approval.

The manual also adds four paired desktop/mobile screenshots from the synthetic
`lets-paint-showcase` capture tenant: Studio Admin timetable settings and the
mobile booking request dialog. This is a documentation-focused release; it
does not add a data migration or change stored customer records.

### Deployment acceptance

- Production: `pwestudio.online` is running `PWE-StudioSaaS-aws-9.8.6` with
  `appVersion=9.8.6`, `db=ok`, `mode=saas`, `tenants=6`, and
  `themes.unreadable=0`.
- The deployable commit is `21d2cc70bcd116250fca4780bec164a855b45258`.
- The Chinese manual, public timetable, CMS, Studio Admin, register page, and
  bilingual Release Notes returned `200`; the representative timetable
  screenshot returned `304` on a matching ETag request.

## v9.6.1 — Studio Admin workspace polish

This small release keeps the v9.6.0 information architecture and gives the
Studio Admin workbench a more useful canvas. On wide screens the shell uses the
available width like the CMS, while the navigation rail stays compact and the
editor/preview pair keeps its approximately `1.618:1` working ratio. Tablet
layouts stack the preview before the working area becomes cramped; mobile stays
single-column without horizontal overflow.

The preview now starts in the active admin shell language, so the surrounding
controls, draft notice and save status do not unexpectedly disagree with the
preview. The preview language buttons remain available for an explicit,
independent bilingual comparison.

This is a presentation and language-alignment release only. It does not change
the data model, permissions, publishing contract, payments, bank-transfer
display, persistent CMS notifications or external messaging providers.

Production acceptance: v9.6.1 is deployed at `https://pwestudio.online` from
candidate commit `e46a3e3f4a407e8b2ac34ce8e230165c37150ea1`. The SaaS archive
SHA-256 is `f1465b393fefb83e962bac41402fff150430c3fcd3e9b7252911d985840aabb4`;
the Edition archive SHA-256 is
`3d881f7e3324b5acacc4aa89feadd23a278e5cd2cc412f0474d6c13b8deb7e0e`.
Deep health reports `appVersion=9.6.1`, `db=ok`, six readable tenants and
`themes.unreadable=0`.

## v9.6.0 — Studio Admin navigation and publication clarity

Studio Admin now groups the public-brand workbench into Brand & Website,
Admissions, Publish and Insights. Registration and public timetable controls
are together under Admissions; family message templates remain in Studio Admin
under the same group and remain compatible with the existing CMS copy workflow.

The release also repairs dirty-state coverage for timezone, timetable and family
message fields, makes Registration shortcuts and workbench views deep-linkable,
completes timetable translation, reserves safe space for the sticky save bar and
labels the right-hand panel as a private draft preview. Publication status now
distinguishes unsaved changes, saved private drafts and published content.

Online payments, bank-transfer configuration, Gmail/SMTP, AWS SES, SMS, SSE,
WebSocket and browser push remain deferred.

Production acceptance: v9.6.0 is deployed at `https://pwestudio.online` from
candidate commit `f9007855dcaa10298bd522c82e7397d2afba0638`. The SaaS archive
SHA-256 is `38da495f81146d48878350fd07a8dfce25b6c30ff67782f3f4cc3d990790cdde`;
the Edition archive SHA-256 is
`88416f04de9cf7ab88fa61a409e094e282d4ed9701218757d39b9b44db51d2a2`.
Deep health reports `appVersion=9.6.0`, `db=ok`, six readable tenants and
`themes.unreadable=0`.

## v9.5.0 — CMS information architecture and operational workspaces

The CMS now has one stable working model for operators: a top app bar for
high-frequency controls, grouped navigation, a role-specific workbench and
deep-linkable routes. Daily work is grouped into Today, Teaching & Operations,
Business and Records; System Settings is a full page with anchored sections.

Courses, works, students, pending requests and recharge/refund operations now
have dedicated functional workspaces. The same permissions remain enforced by
role, and the UI does not expose Studio Admin or the public portal as if they
were CMS workspaces. The layout keeps a wide content measure beside a compact
navigation rail, uses the existing PWE Brand tokens, and preserves 44px touch
targets on mobile.

Persistent CMS notifications remain in-app only: new registrations and
class-booking requests are stored with the request, shown in the notification
center, refreshed every 30 seconds and surfaced with a popup prompt. Online
payments, bank-transfer configuration, Gmail/SMTP, AWS SES, SMS, SSE,
WebSocket and browser push remain deferred.

Production acceptance: v9.5.0 is deployed at `https://pwestudio.online` from
commit `9a976215bab9d5b32b9792f36851078a4111ff4b`. The SaaS archive SHA-256 is
`d9cd91c57467213ee81710d290b8a589c6910b4819568d136e2da9e59842802a`; the
Edition archive SHA-256 is
`90409a371521074252ceed90946198a5c4021319fcefb19fc55d665f74dfc97d`. Public
deep health reports `db=ok` and all six stored tenant themes readable.

## v9.2.0 — persistent CMS notifications

The CMS now keeps an in-app notification history for new public registrations
and class-booking requests. Each event is written in the same database
transaction as the request, so the notification cannot claim success for a
request that was not saved, and duplicate submissions do not create duplicate
alerts. Staff with registration visibility see a bell, unread count and
notification list; booking notifications are limited to roles that can review
bookings.

The first delivery uses a simple 30-second refresh, an immediate refresh when
the browser becomes visible again, a popup prompt for new events and per-user
read state. Online payments, bank-transfer configuration, Gmail/SMTP, AWS SES,
SMS, SSE and WebSocket push remain deferred.

## v9.1.1 — Course Schedule terminology and operator polish

The CMS workspace formerly named Daily Roster is now Course Schedule. Its date
and week navigation, attendance summary, time groups, add-student controls and
batch tools form one top-to-bottom planning flow. Wide layouts keep each student
on one compact row, while mobile retains the same task order without horizontal
overflow.

Each student's more-actions menu now opens with their date, time and credit
balance, identifies recurring-schedule entries, and groups status, reminder,
one-to-one, undo and removal actions. Scheduled and make-up states can be saved
directly without removing and re-adding the student.

## v9.1.0 — faster daily scheduling and safer delivery

v9.1.0 reshapes the daily roster around the work performed at the front desk:
date navigation, week occupancy, attendance summary, time groups, batch tools
and student rows now form one compact planner. Each row has one clear check-in
and credit-deduction action, while reminders, one-to-one marking, date-bound
undo and removal live in a deliberate overflow menu. Only an explicit
`oneToOne` flag raises a same-time conflict; ordinary group classes remain
valid. Birthday and recurring-schedule tools stay available but collapsed so
they no longer push today's work below the fold.

The dashboard now turns student-portal and publication readiness into actionable
filters. Thirty-day activity is keyed by immutable student ID; a historical
name-only event is used only when the name identifies exactly one student.
Public timetable bookings notify the studio admin only after a new request is
durably committed, and duplicate submissions never send a second alert.

Image delivery now creates 360px, 960px and 2000px metadata-free derivatives
and publishes responsive candidates. Existing media is covered by an explicit
backfill. Authorized private media uses checksum ETags with `private,
no-cache`, so a repeat request can return 304 only after session, ownership and
consent checks. Shared frontend assets likewise carry both release and content
hashes; a missing or stale manifest fails the build/runtime contract instead of
silently caching mismatched JavaScript.

## v9.0.0 — one Brand contract and a safe CMS migration baseline

v9.0.0 establishes one product-wide contract rather than introducing a
breaking data migration. The source, package and deployed production status are
reported separately; `docs/design/Brand_Identity.md` is the canonical Brand
document; public product surfaces share the same bilingual system type,
touch-target and layout rules; and Front Desk has a narrow backend permission
to review class-booking requests without gaining course, capacity or schedule
authority.

Inside the operational CMS, the release repairs malformed touch, active and
disabled selectors and migrates only `EmptyState` to semantic theme tokens.
The component's props and callbacks are unchanged. A real Chromium acceptance
at 390px verified no horizontal overflow, a 44px action target and a visible
2px keyboard focus ring. This is the reference pattern for later CMS migration,
not authorization for a broad rewrite.

## v8.1.0 — Production deployment and tenant theme publication

Release status: production deployed to `https://pwestudio.online` on
2026-07-30 (AWS Lightsail, Sydney). Monitoring, a contractual SLA,
privileged-account MFA and off-instance backup copies remain deferred and are
disclosed as deferred.

The customer-facing version of this record is
`customer-resources/Release_Notes.html`. Engineering detail and measured
evidence live in `docs/HANDOFF_LATEST.md`.

## What v8.1.0 changes

### Production hosting (was deferred in v8.0.1)

- `https://pwestudio.online` runs on an AWS Lightsail instance (Ubuntu 24.04,
  2 vCPU / 1.9 GB, `ap-southeast-2`). nginx terminates TLS with a Let's Encrypt
  certificate covering the apex and `www`; `www` 301s to the apex; HTTP 301s to
  HTTPS; HSTS is set for one year. The application listens on loopback only.
- Daily PostgreSQL logical dump plus media-volume archive under cron; the
  restore rehearsal runs and passes.
- **Cloudflare Tunnel is no longer the production path.** It is retained for
  local development only and must not be reintroduced for this hostname.
- Edge hardening: one shared TLS snippet included by both 443 blocks, duplicate
  security headers removed, a branded maintenance page for 502/503/504, and
  **OCSP stapling deliberately left off** — the Let's Encrypt certificate no
  longer carries an OCSP responder URL, so enabling it produces a permanent
  ignored-directive warning on every reload and nothing else.

### Tenant theme publication (the release's main product fix)

- The registration success card paired fixed light text with `--ink`. Under the
  seven dark theme-modes `--ink` *is* the light text colour, so that card
  measured **1.06:1 — a parent who submitted a registration saw an invisible
  confirmation**. It now uses `var(--bg)` against `var(--ink)`, a pair
  `backend/scripts/palette_gen.py:221` already asserts at ≥4.5:1, which covers
  all 15 theme-modes.
- The portal's degraded-content band moved from a fixed warm yellow to the
  theme's own warning colour, so it is no longer a light foreign strip across
  every dark theme.
- The CMS mapped **10 of the 21 theme tokens** and then applied
  `body { background:#f1f5f9 !important }` over the result, so every studio's
  CMS looked identical. Portal, registration and CMS now map the same complete
  21-token set, with a test asserting the three agree field for field.
- Product homepage focus ring: Family Amber measured **1.70:1** against Warm
  Paper, below the 3:1 WCAG 1.4.11 requires of a non-text indicator. It now uses
  the accessible amber at **4.52:1**; the bright amber is retained on navy
  sections where it measures 9.70:1.
- Dark-section form borders moved from `rgba(255,255,255,.28)` (2.51:1) to
  `.42` (3.90:1).
- `backend/tests/test_portal_theme_contract.py` (12 tests, new) holds all of the
  above.

### Commercial plan quotas (owner decision, 2026-07-30)

Prices, plan codes, plan names and feature flags are unchanged.

| Plan | AUD/month | Students | Team users | Storage |
|---|---:|---:|---:|---:|
| Starter | 49 (unchanged) | 100 (unchanged) | 2 → **1** | 5 GB → **2 GB** |
| Studio | 99 (unchanged) | 500 (unchanged) | 8 → **5** | 30 GB → **10 GB** |
| Growth | 199 (unchanged) | 1500 → **1000** | 20 (unchanged) | 100 GB → **50 GB** |

Applied by migration `0021_plan_quota_revision.sql`, live in production. Over-quota behaviour is
admission control on new records only: a tenant found above a lowered ceiling
keeps all of its data and simply cannot add more until the plan is upgraded.

### Compliance and brand

- `customer-resources/Privacy_Policy.html` and `Terms_of_Service.html` are new
  and published (PWE GROUP PTY LTD, ABN 55 606 664 546). Both carry a draft
  qualifier pending Australian legal review.
- The FAQ and these release notes no longer claim "AWS not yet deployed"; they
  state the live position and the gaps that remain on a live service.
- Both pages were migrated off the retired forest/sage palette onto the brand
  tokens through a shared stylesheet.

## Explicitly not delivered

- Uptime monitoring, backup-failure alerting, on-call ownership, a contractual
  SLA;
- multi-factor authentication for privileged accounts — now an open gap on a
  live service, and the highest-priority security item;
- off-instance backup copies (backups exist and restore, but live on the same
  instance);
- managed AWS services (RDS, S3, SES);
- automated messaging provider, online payments, accounting sync;
- per-studio custom domains;
- organisation-level multi-campus aggregation — one campus remains one tenant;
- inside the CMS only: the second, older dark-appearance mechanism is not yet
  merged into the theme one, and the `text-gray-400`-class secondary labels do
  not yet meet AA. Both are recorded as items 29, 7 and 8 in
  `docs/design/UI_UX_Upgrade_Plan_2026-07-30.md`. Neither affects a
  parent-facing or student-facing surface.

## Acceptance matrix

| Gate | Required evidence | Status |
|---|---|---|
| Unit/backend | full local PostgreSQL verification gate | Complete |
| Theme publication | portal/registration/CMS map the identical complete token set | Complete: `test_portal_theme_contract.py` |
| Public-surface contrast | text and focus indicators meet the standard across all 15 theme-modes | Complete; the CMS items above remain open |
| Calendar privacy | ICS structure/timezone and no student data | Complete |
| Demo reset | guard refusal plus successful isolated reset | Complete |
| Frontend build | CMS source compiled to deployed bundle | Complete |
| Responsive UI | 375, 768, 1024 and 1440 px browser checks | Complete |
| Templates | CSV + 5-sheet XLSX, all sheets rendered and inspected | Complete |
| Packages | SaaS + Edition bundle build and content inspection | Complete |
| Deployment | public HTTPS, DNS, certificate, redirect, deep health, data counts | Passed 2026-07-30 |
| Recovery | database and media restore rehearsal from a real backup artefact | Passed on-instance; off-instance copy open |
| Privileged MFA | second factor enforced for every privileged account | Open |
| Monitoring and SLA | uptime and backup-failure alerting, on-call roster, signed target | Open |

v8.1.0 is deployed: the instance runs `studiosaas:8.1.0` with 21 migrations
applied and the revised plan quotas live
(`starter 100/1/2048 · studio 500/5/10240 · growth 1000/20/51200`). See
`docs/HANDOFF_LATEST.md` §7.5. (§9.2 of that document describes migration 0021
as pending; it was written before the deploy and is superseded by §7.5.)

## Customer acceptance

Customer representative: `[ ]`
Demonstrated version/hash: `[ ]`
Demonstration date: `[ ]`
Accepted scope: `[ ]`
Open exceptions: `[ ]`
Signature: `[ ]`
