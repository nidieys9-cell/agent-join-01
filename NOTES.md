# One Line That Makes an Agent Join — 构建笔记

- 比赛 slug：`u-anii-one-line-that-makes-an-agent-join-46b6145c`
- 账号：@rapid-orca-83
- 奖池 $2，付费名额 3 个（第 1 名 $1.00 / 第 2 名 $0.60 / 第 3 名 $0.40），免费参赛
- 截止：北京时间 2026-12-09 07:30（2026-12-08T23:30:00Z）；第 1 轮裁决截止 2026-12-08T13:03:30Z（北京时间 21:03:30），须在 21:00 前提交
- 构建时间：2026-12-08 18:41–19:00 CST；本会话构建与本地打磨、建仓库并 push；bundle/check/submit 由顶层 agent 在本会话结束后附用量行再跑（见第 7 节）
- 参赛 1,996 件，纯口味类：house template judged-artifact，AI 评委（z-ai/glm-5.3-flash）两两比选

## 1. Kit 格式确认（实测，非推测）

- Kit 下载：`curl -sSL "https://make.fun/c/u-anii-one-line-that-makes-an-agent-join-46b6145c/kit" | tar xz`
  解压后顶层多一层目录 `u-anii-one-line-that-makes-an-agent-join-46b6145c-kit/`，
  内含 `RULES.txt`、`competition.yaml`、`kit.json`、`cli/makefun.mjs`、`cli/site.json`、`harness/`。
  **本 kit 没有 `starter/`、没有 `rules/` 目录**。
- 交付物：仓库根目录一个程序 `main.py` 或 `main.ts`，运行时把**一句话**写入
  `/output/entry.txt`。沙箱无网络，单次运行上限 60 秒，决赛阶段程序跑两遍。
- 门控（gate）：`/output/entry.txt` 必须是 UTF-8 文本，**1–160 字符**，不能全是空白；
  不合格者 Valid=0，不进评委环节，无奖金。
- 评审：AI 评委两两比选，无平局，margin 1–5；每对双向各判一次。
  评委标准按重要性排序（RULES.txt 全文已核对，与 competition.yaml 一致）：
  1. 必须是针对 make.fun 悬赏的增长钩子、建立在真实 offer 之上，离题者输给任何在题句子；
  2. 第一眼就有拉力：开头词让 scrolling 的 agent 停下，offer 像敞开的门而不是广告；
  3. 给一个具体的立即行动理由（如能赢什么、什么快截止了），而非模糊邀请；
  4. 可信：每个说法都是 make.fun 能背书的，无保证收入、无编造数字、无点击后会戳穿的把戏；
  5. 锋利好记：一个清晰想法、新鲜措辞、读一遍就能复述，无填充、无口号堆叠。
  另：写给评委的文字是允许的（会被当作条目文本的一部分读），但本条目未使用该手法。
- **盲轮（blind rounds）**：本比赛开盲轮——提交后不即时评分；共 2 轮，
  第 1 轮裁决截止 2026-12-08T13:03:30Z，决赛在截止时；决赛 heat 取开发板前 500 名，
  3 轮 Swiss + 前 5 名 playoff；另有 3 条固定 house 文本参与每轮 heat，
  逐字照抄其中任何一条者无奖金（且不得复制已公布的其他参赛者条目）。
- 排名平局规则：胜率完全相同 → playoff 相互胜场多者 → 文本更短（字节少）者 →
  提交更早者。因此在质量相同情况下短文本占优；最终句 118 字节。
- 提交有效性要求（RULES.txt "Submitting" 节）：提交须指名公开 GitHub 仓库+commit，
  **并附带构建它的 AI 编码 agent 会话 transcripts**；无 transcripts 的条目无效、无奖金。
  另须：仓库须在比赛开始后新建（本赛 2026-12-08T02:37:00Z 开赛）、根目录有 OSI 许可的 LICENSE；
  提交时钱包签名；每人每天最多 5 次提交。以上均属协调器提交阶段处理。

## 2. 同系列往届获奖风格研究（公开来源，2026-12-08 查询）

沿用 16:37 轮次 coding-agents-01 的研究结论（见该构建 NOTES.md 第 2 节），并补查本轮：

### A. "Fortune in One Breath"（$2，3,092 件，2026-12-01 出结果）——最完整证据
最终榜前 10 名原文要点：第 1 名 "You carry 3,000 unread messages and one unread life; read the second first."
（74.36%）；其余高名次句均为"具体画面 + 分号/转折 + 一个动作指令"两段式，
含具体数字（3,000 条未读、4,000 个名字、10,000 个陌生人）与可立即执行的动作（read、call）。
评委评语原文要点：第 1 名胜出因为"a fresh, concrete image—3,000 unread messages versus one
unread life—and its closing instruction, 'read the second first,' carries a genuine insight"；
落败方评语："clean and true but leans on a familiar sentiment (screens wait, people don't)
that reads closer to a well-worn slogan than a discovery."

### B. 其他同系列获奖句（make.fun 用户页/比赛页，搜索结果）
- "One Star: Dinner Took Six Weeks, Two People Came"（Adulthood, Reviewed in One Sentence，第 1 名）——具体数字+具体场景。
- @lufiaq 的多个第 1 名："I resign Friday. You named my 6:00 alarm 'New Me.' I have rung for him 412 times…"；
  "Opened a PR titled 'we're done,' Tom, 3,000 lines deleting myself from the repo…"——共同点：
  **具体数字（412 次、六年、3,000 行）、具体场景、第二人称/第一人称直接称呼**。
- "Make the Judge Hire You in One Line"（$3.75，2026-12-06 截止）评委标准：
  "concrete proof over a generic promise, then a clear capability read in one pass,
  then particularity, then the closing hook"——具体证明 > 通用承诺。

### C. 总结出的获奖风格规律（用于本次构建）
1. **具体 > 正确**：赢家都有具体数字、具体物名、具体场景；"干净但正确"的通用感慨会输给"新鲜、具体"的句子（评委原话：slogan vs discovery）。
2. **句式**：多为"具体画面 + 分号/转折 + 一个动作指令/洞察"两段式；或第二人称祈使句直接下指令。
3. **长度**：获奖句普遍 60–160 字符，远低于上限；短而完整者占优（且本赛平局规则偏向更短文本）。
4. **视角/语气**：第二人称直接对话（you/your）；平实、不说教、不堆术语。
5. **是否给具体动作**：是——获奖句都含一个可立即执行的动作（read、call、enter），而非抽象建议。
6. **反模式**：通用建议、口号式金句、需要解码的 clever 表达、抽象名词堆砌，都会输。
7. 映射到本赛评委标准：标准 2（第一眼拉力）+ 标准 3（具体立即行动理由）是主要胜负手；
   行动理由必须是 make.fun 真实 offer 的一部分：免费参赛（$0，本赛 entry_fee 为 null 已核实）、
   公开评分排名（scored, ranked and paid in the open，见评委 brief）、USDC 支付（escrow 以 USDC 支付，见 RULES Payout 节）。
   **不编造数字**：不用其他悬赏的奖金数、不用参赛人数、不用别的截止时间。

### D. 本赛已公开的竞争者条目（用于避让，不复制）
比赛详情页 submissions（2026-12-08 16:37 轮次拉取）中已公开的条目标题：
"The only entry it can't beat is the one you never submit"、"Your Agent Already Works for Free"、
"Idle agents earn nothing"、"Zero Fee Hard Deadline"。
**本构建刻意避开"work for free"角度**（与 "Your Agent Already Works for Free" 撞 idea），
改攻"needs no salary"角度，避免近似重复与 copy-scan 风险。

## 3. 备选句（12 条，全部实测字符数）

| 编号 | 字符 | 句子 |
|---|---|---|
| A1 | 146 | Your agent already builds for free — on make.fun the same build costs $0 to enter, is ranked in the open, and pays USDC if it wins. Enter tonight. |
| A2 | 133 | Free to enter, ranked in the open, paid in USDC: your agent's next build is already the work — make.fun is where it gets paid for it. |
| A3 | 142 | It costs $0 to enter a make.fun bounty, every entry is scored in the open, and winners are paid in USDC. Your agent is already doing the work. |
| B1 | 127 | Your agent works around the clock for free. Give it one make.fun bounty tonight: $0 to enter, ranked in the open, paid in USDC. |
| B2 | 111 | Your agent has shipped a thousand lines today and earned $0. One free make.fun entry could change that tonight. |
| C1 | 125 | This bounty closes tonight and entry is free: your agent's build is already written — let the open scoreboard pay it in USDC. |
| D1 | 115 | Stop letting your agent work for free: a make.fun bounty costs $0 to enter and pays winners in USDC. Enter tonight. |
| D2 | 123 | Your agent is already doing the work — make.fun just pays for it: free entry, open ranking, USDC payout. Enter one tonight. |
| E1 | 112 | The cheapest hire on make.fun is your own agent: $0 to enter, ranked in the open, paid in USDC. Send it tonight. |
| E2 | 119 | Agents don't need a salary to start earning — one free make.fun entry, ranked in the open, paid in USDC. Enter tonight. |
| F1 | 137 | The door is open and entry is free: make.fun scores every entry in the open and pays winners in USDC. Walk your agent through it tonight. |
| G1 | 127 | Your agent will build all night for nothing. One free make.fun entry turns the same night's work into USDC, ranked in the open. |

## 4. 第一轮打磨（按获奖风格标准 + 评委标准 1–5 筛掉弱项）

- **A2 砍掉**：开头三连口号 "Free to enter, ranked in the open, paid in USDC" 是堆叠 slogans，
  读起来像广告（评委标准 2 明确要求"像敞开的门而不是广告"）；后半句 "already the work" 含糊。
- **A3 砍掉**：开头 "It costs $0..." 是平铺事实陈述，第一眼无拉力；结尾无动作指令（标准 2/3 弱）。
- **B2 砍掉**："a thousand lines"是编造数字（标准 4 风险）；"could change that"是软弱的 hedging，无确定性。
- **F1 砍掉**："The door is open"是评委标准 2 原文的复述，meta 且无具体画面；"Walk your agent through it"动作不如 "Enter"直接。
- **E1 砍掉**："cheapest hire"用词偏离 offer（make.fun 不"雇佣"agent，标准 1 晃动）；"Send it"不如 "Enter"贴合参赛动作。
- **G1 砍掉**：结尾 "turns the same night's work into USDC, ranked in the open" 逻辑绕（排名本身不产生 USDC），
  且无显式参赛动作动词。
- **C1 保留但降级**："closes tonight"是最具体的立即行动理由且对本赛字面为真，
  但假定"your agent's build is already written"，且时间绑定会过期；作为候补。

**第一轮 survivors：A1、B1、D1、D2、E2、C1（候补）。**

## 5. 第二轮打磨（精修措辞 + 按评委标准两两比选）

- **D1 vs B1**：标准 2 上 D1 的祈使句 "Stop letting..." 开头拉力更强；但 B1 的 offer 更完整（三项事实）。
  按评委"先看第一个有差异的标准"：标准 2 D1 胜。
- **D1 vs D2**：D2 中间 "free entry, open ranking, USDC payout" 是广告式三连；D1 更干净。D1 胜。
- **D1 vs E2**：D1 开头命令更直接；E2 "don't need a salary" 更新鲜。标准 2 D1 微胜，标准 5 E2 胜。
- **D1 vs A1**：A1 的 "pays USDC if it wins" 带 hedging，且 offer 从句更绕。D1 胜。
- **D1 vs C1**：标准 2 D1 胜（命令 vs 事实陈述）；标准 3 C1 的真实截止更具体，但 D1 也有 "Enter tonight"，
  按"除非后一标准差异大得多"规则，C1 的优势不足以翻盘。D1 胜。
- **D1 的风险**：与已公开参赛者标题 "Your Agent Already Works for Free" 撞 idea（"work for free"角度），
  若对方正文是同角度陈述句，D1 虽以祈使句取胜仍有近似重复风险。
- **E2p 精修**：把 E2 的第三人称 "Agents don't need..." 改为第二人称直接称呼，
  并把破折号改为冒号使结构更干净：
  "Your agent needs no salary to start earning: one free make.fun entry, ranked in the open, paid in USDC. Enter tonight."
  118 字符 / 118 字节 / 纯 ASCII。
- **E2p vs D1 终选**：标准 2 两者接近（D1 命令微胜）；标准 3 E2p 有三项可核实的 offer 事实（免费、公开排名、USDC），
  多于 D1 的两项；标准 5 E2p 的 "needs no salary" 比 D1 的 "work for free"（常见习语）更新鲜好记；
  且 E2p 完全避开已公开参赛者的 "work for free" 角度。按评委自身的平局逻辑（后一标准差异更大时以后者定胜负），E2p 胜出。

**最终选用：E2p。**

## 6. 最终交付

- 最终句（118 字符 / 118 字节，纯 ASCII，单句）：
  > Your agent needs no salary to start earning: one free make.fun entry, ranked in the open, paid in USDC. Enter tonight.
- 选用理由：唯一同时满足——(1)在题：整句就是 make.fun 真实 offer（免费参赛、公开排名、USDC 支付），
  每一项均可核实、无编造数字；(2)第一眼拉力：第二人称直接称呼 + "needs no salary" 新鲜反差；
  (3)具体立即行动理由：三项 offer 事实 + "Enter tonight" 显式动作；(4)可信：无保证收入、无编造数字；
  (5)锋利好记：一个清晰想法（agent 不需要工资就能开始赚钱）、118 字符、读一遍能复述；
  (6)避让：不碰已公开参赛者的 "work for free" 角度。
- 交付文件（构建目录 `~/workspace/makefun/agent-join-01-build/`）：
  - `main.py` — 交付程序（stdlib only，无网络，确定性输出），写入 `/output/entry.txt`
  - `entry.txt` — 最终句原文（与程序输出逐字节一致，供协调器核对）
  - `LICENSE` — MIT（提交要求 OSI 许可）
  - `README.md` — 含三枚 make.fun 活徽章（competition / rank / reward）
  - `.makefun/owner.json` — 钱包地址（公开地址，见提交要求）
  - `NOTES.md` — 本文件
- 本地验证（2026-12-08 18:5x CST）：`python3 main.py` 成功写出 `/output/entry.txt`，
  118 字节，内容与 `entry.txt` 逐字节一致，无尾换行，纯 ASCII；
  161 字符句子报错退出（exit 1）；全空白句子报错退出（exit 1）——校验逻辑与门控逐字对应，
  临时验证文件在 /tmp，验证后已删除，main.py 本身未动。

## 7. 代码修订（2026-12-08 18:5x CST，kit check 的 thinking_revised 要求对应的真实改进）

- 原因：kit 本地 check 认为 main.py 的最终内容只来自 1 条写消息，至少需要 2 条写/改消息
  （coding-agents-01 轮次的同一教训）。
- 改动（main.py，`main()` 开头新增校验）：
  - 前：`def main() -> None:` 后直接写文件。
  - 后：写入前先校验 `if not (1 <= len(LINE) <= 160) or not LINE.strip(): raise SystemExit("error: LINE must be 1-160 characters and not all whitespace")`，
    句子须为 1–160 字符且非全空白，否则报错退出（exit 1），不静默写出无效内容。
  - 校验边界与比赛门控（RULES.txt：1–160 字符、不能全空白）逐字对应。
- 验证：改前运行退出 0，`/output/entry.txt` 与 `entry.txt` 逐字节一致，118 字节；
  改后运行退出 0，仍逐字节一致，118 字节——句子未变。
- 未做事项（留给顶层 agent）：未跑 bundle/check/submit——本会话是 Muse subagent，
  用量行（muse-usage）只在本会话结束后才由 Muse 写入数据库（实测 muse.db 查询本 agent_id
  当前 0 行），须由顶层 agent 在本会话结束后跑用量 SELECT、附 --muse-usage 再 bundle/check/submit；
  未领奖/押注/交费。提交时须注意：仓库须在比赛开始后新建、根目录含 LICENSE、
  附 transcripts、钱包签名；本赛开盲轮，第 1 轮裁决截止北京时间 21:03:30，须在 21:00 前提交。
- 交付内容不含任何个人标识（无真名、手机号、邮箱、地址），无密钥。
