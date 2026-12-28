这次我专门从 **Grok Bot、pstack 原版、Claude Code、OpenAI Codex、Addy Osmani、Matt Pocock、Thoughtworks** 的官方文档、工程实践和技能源码中，提炼那些值得长期掌握的**思维模型（Mental Models）**。

我发现，除了之前说的 Inner Loop、Outer Loop，还有不少概念能够改变你使用 AI 开发软件的方式。

尤其值得你掌握的是下面这 12 个。

---

# 一、关于人与 AI 的分工

## 01. Inner Loop / Outer Loop — 内循环与外循环

**来源：Grok Bot 101，Matt Palmer**

Grok 官方案例明确使用了这两个概念。外循环 Agent 从 Slack、GitHub、Notion 等收集信息，整理出干净的任务描述，再交给内循环的 Coding Agent 执行，避免大量无关上下文干扰编码。([grok.com](https://grok.com/guides/bot/grok-bot-101))

| | Inner Loop 内循环 | Outer Loop 外循环 |
|---|---|---|
| 核心职责 | 完成技术工作 | 推动任务完成 |
| 典型工作 | 理解、设计、编码、测试、调试 | 收集需求、协调、跟进、验收 |
| 上下文 | 项目代码、工程规则、技术细节 | 业务目标、优先级、工作状态 |
| 生命周期 | 一个具体任务 | 可以长期存在 |
| Orca 对应 | 项目 Agent | supperBot |

**对你的启发**

你已经在项目里，知道要做什么，直接进入 Inner Loop 就行。

当你需要委托、协调、持续跟进时，Outer Loop 才产生额外价值。

---

## 02. Middle Loop — 监督工程

**来源：Thoughtworks，Supervisory Engineering**

这是我这次发现的一个非常适合你的概念。

Thoughtworks 在传统开发内循环和交付外循环之间，提出了一个新的 Middle Loop，主要负责指导、评估和纠正 AI 的工作。([thoughtworks.com](https://www.thoughtworks.com/en-in/insights/blog/agile-engineering-practices/supervisory-engineering-orchestrating-software-middle-loop))

它关注三个问题。

- **Directing** — AI 是否在解决正确的问题？
- **Evaluating** — AI 的结果是否真的正确？
- **Correcting** — 多个局部正确的实现能否组成正确的系统？

结合你的 Orca，我会这样映射。

```text
                  你
                  │
       ┌──────────┼──────────┐
       │          │          │
  项目 Agent   MyPoteto   supperBot
       │          │          │
   Inner Loop  Middle Loop  Outer Loop
       │          │          │
   技术执行     技术判断     任务管理
   编码测试     独立验收     协调跟进
   自主规划     架构评审     状态汇总
```

这里是我结合你现有架构做的归纳。Thoughtworks 和 Grok 对 Outer Loop 的原始定义略有区别。

**三个 Loop 代表三类职责，可以并列提供服务。无需每个任务依次经过三个入口。**

---

## 03. HITL / AFK — 人在场与人离场

**来源：Matt Pocock**

Matt 提倡先从 HITL 开始，建立信任、完善反馈机制，然后逐步过渡到 AFK。([aihero.dev](https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum))

| 模式 | 全称 | 使用场景 |
|---|---|---|
| HITL | Human in the Loop | 我参与讨论，随时纠偏 |
| AFK | Away From Keyboard | 我交代目标，离开电脑，回来验收 |

这和 Inner / Outer Loop 是两个独立维度。

**项目 Agent 同样可以 AFK，Bot 同样可以 HITL。**

我给你做了一张可以点击的选择表，每种模式都配了实际提问示例。

因此，你以后选择入口时，可以先判断两个问题。

1. 这件事需要我持续参与技术讨论吗？
2. 这件事需要别人替我持续跟进吗？

第二个问题尤其决定了 Bot 的价值。

---

## 04. Human IN the Loop / Human ON the Loop

**来源：Kief Morris，Thoughtworks**

这是我个人最喜欢的一个概念。

Kief Morris 在 Martin Fowler 网站发表的文章中，提出人可以从参与每一次执行，逐步转向管理和改进整个工作循环。([martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html))

| 模式 | 人的工作 |
|---|---|
| Human **IN** the Loop | 参与执行，发现错误，纠正本次结果 |
| Human **ON** the Loop | 设计规则、检测机制和反馈系统，降低错误复发概率 |
| Human **OUT OF** the Loop | 在限定范围内允许系统自主运转 |

举个你自己的例子。

**IN the Loop**

> 这个 SQL 写错了，部分表已经删除时会报错，重新生成。

**ON the Loop**

> 批量清理 SQL 必须支持重复执行。将这个要求沉淀到项目规范，并建立对应的验证用例。

下一次类似任务就有了可复用的保障。

**优秀的 AI 使用者，会逐渐把自己的经验转化为系统能力。**

---

# 二、关于如何让 Agent 真正自主工作

## 05. Harness Engineering — 给 Agent 建立工作环境

**来源：OpenAI**

这是 OpenAI 构建大规模 Agent 驱动软件时总结的重要经验。

他们遇到 Agent 做不好任务时，会追问一个问题。

> Agent 究竟缺少什么能力？怎样让它能够发现并使用这种能力？

他们让每个 worktree 都可以独立启动应用，让 Agent 能读取日志、指标、链路和浏览器状态，自行完成验证。([openai.com](https://openai.com/index/harness-engineering/))

结合你的项目，我认为 Harness 包括以下部分。

| 组成 | 作用 |
|---|---|
| `AGENTS.md` | 项目导航、工程约束 |
| Skills | 专业方法、操作流程 |
| MCP / CLI | 获取信息和操作系统的能力 |
| 测试框架 | 判断结果是否正确 |
| 日志和指标 | 观察运行状态 |
| Worktree Setup | 自动准备执行环境 |
| Hooks / CI | 强制执行关键规则 |
| Sandbox / Permissions | 限制操作权限 |

你之前遇到的 worktree 里找不到 pstack 的问题，就属于 Harness Engineering 的范畴。

**理想状态是新建一个 worktree，启动任何一个适配的 Coding Agent，就具备开展项目工作的条件。**

---

## 06. Closed Feedback Loop — 闭合反馈循环

**来源：Grok、Claude Code、OpenAI**

这是几家共同强调的实践。

Agent 应当能够自行获得判断结果的信号，并据此继续修正。([grok.com](https://grok.com/guides/bot/grok-bot-for-engineering))

```text
       理解目标
           ↓
       实施修改
           ↓
       执行验证
           ↓
       判断结果
       ↙       ↘
    未通过      通过
       ↓         ↓
    分析原因    交付证据
       ↓
    修正实现
       └──────→ 再次验证
```

一个项目能否真正无人值守，首先要看它有没有完整的反馈循环。

| 任务 | 应当具备的反馈信号 |
|---|---|
| API 开发 | 请求、响应、数据库状态 |
| 性能优化 | Benchmark、延迟分布、成功率 |
| 前端开发 | 页面交互、截图、浏览器错误 |
| 数据迁移 | 逐笔对账、差异明细 |
| Bug 修复 | 修复前失败、修复后通过的回归测试 |

**如果 Agent 每做一步都需要你告诉它对不对，你就成为了它的测试系统。**

---

## 07. Context Engineering — 上下文工程

**来源：Anthropic**

Anthropic 将上下文视为一种有限资源。随着无关信息增加，模型可能逐渐失去对关键约束的关注。([anthropic.com](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents))

这里有两个值得长期记住的概念。

- **Context Pollution** — 上下文污染。大量无关信息掩盖了真正重要的信息。
- **Context Rot** — 上下文退化。随着上下文不断增长，模型利用有效信息的能力下降。

OpenAI 的 Codex 文档也使用了这两个概念，并建议将大量独立探索工作交给子 Agent，主会话保留决策和结论。([learn.chatgpt.com](https://learn.chatgpt.com/docs/agent-configuration/subagents))

这直接解释了我们之前的几个架构选择。

| 做法 | 原因 |
|---|---|
| 每个独立功能使用独立会话 | 隔离业务上下文 |
| 同一功能的追问复用会话 | 保留已有决策和事实 |
| 独立评审使用新会话 | 减少原实现思路的影响 |
| 一个项目默认一套完整技能体系 | 减少工作流冲突 |
| Bot 派工只传必要背景 | 减少上下文污染 |
| `AGENTS.md` 保持精简 | 将注意力留给当前任务 |

我会把它总结为一句话。

**执行需要上下文连续性，独立判断需要上下文独立性。**

---

## 08. Deterministic / Non-deterministic — 确定性与非确定性

**来源：Claude Code 官方最佳实践**

Claude 官方把约束分成两类。([code.claude.com](https://code.claude.com/docs/en/best-practices))

| 非确定性指导 | 确定性机制 |
|---|---|
| Prompt | 脚本 |
| AGENTS.md / CLAUDE.md | 类型系统 |
| Skills | Linter |
| SOUL.md | Hooks |
| 自然语言约束 | CI 检查 |
| 要求 Agent 谨慎操作 | 权限控制、沙箱 |

这对你管理 Skills 非常有价值。

例如，需要确保项目只使用一套完整工程技能体系时，可以在 `AGENTS.md` 中声明选择，同时在 worktree 初始化环节检查实际安装和启用的套件。

又例如，禁止生产环境误操作，需要配套真实的权限限制。

**允许判断的事情交给模型，绝不能违反的规则交给程序和权限机制。**

---

# 三、关于 pstack 中特别优秀的工程思想

我这次重点查的是 Lauren Tan 维护的 `cursor/plugins/pstack` 上游原版。

有意思的是，**pstack 的作者 Lauren Tan 同时也是 Grok 官方商城 Engineering Lead Bot 模板的作者。** ([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/.cursor-plugin/plugin.json))

她在两个产品中分别实践了工程执行与任务管理。

## 09. Attack the Premise — 质疑共同前提

这是 pstack 中我非常推荐的一条原则。

当两个或更多基于同一假设的修复方案，在同一个验证条件下失败时，必须重新检查它们共同依赖的假设。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/principle-attack-the-premise/SKILL.md))

例如，某个接口响应慢。

- 第一次优化 SQL，没有改善。
- 第二次增加索引，仍然没有改善。
- 第三次准备增加缓存。

这时候先停下来。

**我们有什么证据证明瓶颈在数据库？**

真正的问题可能出在连接池等待、下游服务或者序列化。

以后你发现 Agent 反复修不好某个 Bug，可以直接说：

> 先停止继续打补丁。列出前两次修复共同依赖的假设，设计一个能证伪该假设的实验。

---

## 10. Build the Lever — 构建可复用的工具

pstack 建议，对于有一定复杂度的任务，优先构建能够完成或验证这项工作的工具。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/principle-build-the-lever/SKILL.md))

| 普通做法 | Build the Lever |
|---|---|
| 手动核查 100 张表 | 构建批量核查脚本 |
| 手动比较两个数据库 | 构建可重复执行的对账工具 |
| 逐个修改 50 个调用方 | 编写自动化迁移工具 |
| 每次重新分析发布日志 | 建立诊断命令 |
| 每次告诉 Agent 如何验证 | 建立项目专属验证 Skill |

尤其值得记住的是 pstack 的一个观点。

**能用确定性工具解决的批量任务，优先使用工具，再考虑多 Agent 并行。**

这也意味着 AI 带来的收益可以不断积累。

---

## 11. Prove It Works / Explain the Number — 证明结果，解释数字

pstack 将这两条单独列为工程原则。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/principle-prove-it-works/SKILL.md))

### Prove It Works

直接检查真实产物。

| 说法 | 更可靠的证据 |
|---|---|
| 编译成功 | 实际功能运行成功 |
| 数据迁移完成 | 源和目标逐笔对账一致 |
| 配置修改成功 | 运行中的程序读取到了新配置 |
| 技能安装成功 | 新会话实际发现并正确使用 |
| 修复了重复入账 | 实际重复请求后账目保持正确 |

### Explain the Number

我们之前做过的性能验收样例特别典型。

| | 旧版 | 新版 |
|---|---:|---:|
| 耗时 | 200ms | 120ms |
| 成功笔数 | 80 | 45 |
| 成功吞吐 | 400 笔/s | 375 笔/s |

耗时下降了 40%，但在相同整批计时口径下，有效吞吐下降了 6.25%。

所以，看到一个漂亮的数字，需要继续追问。

- 实际测量了什么？
- 有没有跳过工作？
- 有没有增加失败？
- 是否具备可比性？
- 限制性能的真正因素是什么？

这就是专业工程判断。

---

# 四、关于如何扩大 AI 的工作规模

## 12. Manage Work, Not Sessions — 围绕交付物管理工作

**来源：OpenAI Symphony**

OpenAI 在使用大量 Codex Agent 时，发现工程师同时管理约 3～5 个会话后，上下文切换开始成为明显负担。

后来他们开发了 Symphony，以任务管理系统作为协调中心，围绕任务、依赖关系、工作区和交付结果组织工作。([openai.com](https://openai.com/index/open-source-codex-orchestration-symphony/))

这个经验对 Orca 非常有启发。

你不应该需要记住：

- 哪个终端正在运行？
- 哪个 Agent 上次做到哪里？
- 哪个 worktree 需要继续？
- 哪个 PR 还在等待检查？

你应该主要关心：

| 工作事项 | 当前状态 | 是否需要我 |
|---|---|---|
| CrmUser 缓存修复 | 回归测试中 | 否 |
| PointOps 性能优化 | 等待确认性能目标 | 是 |
| 数据迁移方案 | 独立评审中 | 否 |
| 新功能开发 | 待验收 | 是 |

在 Orca 中，Items 很适合承载这类信息。

**Bot 管理任务状态，Agent 管理技术执行，人管理目标和决策。**

---

# 五、另外四个非常值得借鉴的技巧

| 思想 | 来源 | 核心做法 |
|---|---|---|
| **Vertical Slice** 垂直切片 | Matt Pocock | 每次完成一条可独立验证的业务路径，尽早暴露集成问题。([raw.githubusercontent.com](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-tickets/SKILL.md)) |
| **Doubt-Driven Development** 怀疑驱动开发 | Addy Osmani | 对关键决策启用独立上下文，提供产物和约束，主动寻找反例。([github.com](https://github.com/addyosmani/agent-skills/blob/main/skills/doubt-driven-development/SKILL.md)) |
| **Encode Lessons in Structure** 将经验固化到结构 | pstack | 反复纠正的问题优先转化为类型、检查、脚本和测试。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)) |
| **Depth before Parallelism** 先保证质量再扩大并行 | pstack | 先让一个 Agent 能够可靠交付，再扩大到多个 Agent。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/README.md)) |

最后一个尤其重要。我们之前花了不少时间讨论 Bot 数量、技能数量和多 Agent 协作，我认为现阶段更值得投入的是单个项目 Agent 的自主交付能力。

---

# 六、这些思想如何应用到你之前的 Skills 验收？

Anthropic 的 Agent 评估实践中，有两个非常漂亮的指标。

- **pass@k** — 尝试 k 次，至少有一次成功的概率。
- **pass^k** — 连续 k 次全部成功的概率。([anthropic.com](https://www.anthropic.com/research/demystifying-evals-for-ai-agents))

假设某项任务独立执行时，单次成功率为 90%。

| 尝试次数 | 至少成功一次 | 全部成功 |
|---|---:|---:|
| 1 次 | 90% | 90% |
| 3 次 | 99.9% | 72.9% |
| 5 次 | 99.999% | 59.05% |
| 10 次 | 接近 100% | 34.87% |

这两个指标回答了完全不同的问题。

- 探索一个创新方案，可以关注 pass@k。
- 建立无人值守工程流程，应当关注 pass^k。

回看我们之前的 MyPoteto 技能验证，我认为还要进一步区分以下五个层次。

| 层次 | 验证内容 |
|---|---|
| 可访问 | Worker 能读取技能文件 |
| 可发现 | 新建 worktree 后原生发现技能 |
| 可选择 | 普通自然语言任务能自主选择正确技能 |
| 可应用 | 技能确实改变了执行行为和产物质量 |
| 可重复 | 多个独立新会话都能稳定完成 |

之前显式指定私有路径的测试，主要证明了可访问以及在明确指导下的应用能力。

真正验证新架构，还需要进行自然任务盲测，并增加不应触发相关技能的对照任务。这与 pstack 自己的技能评估方法也一致。([raw.githubusercontent.com](https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/playbooks/eval.md))

---

# 七、最终提炼成你的 AI 工作哲学

如果要从上面所有经验中，提炼出最值得你长期坚持的十条，我会选择这些。

| 原则 | 实践 |
|---|---|
| **1. 扁平化协作** | 能直接对话就直接对话，减少无价值转交 |
| **2. 一个任务一个规划者** | 让最接近代码的 Agent 决定技术实现 |
| **3. 按职责划分 Bot** | 按项目选择工程技能体系 |
| **4. HITL → AFK** | 先参与建立信任，再逐步放手 |
| **5. 闭合反馈循环** | 让 Agent 能自己判断对错 |
| **6. 上下文隔离** | 同任务保持连续，独立评审保持独立 |
| **7. 证据驱动验收** | 以真实行为和可复核结果判断完成 |
| **8. 经验结构化** | 将重复纠正转化为工具和工程规则 |
| **9. 管理交付物** | 让 Bot 处理会话、工作区和跟进细节 |
| **10. 持续简化** | 定期检查哪些流程、规则和技能已经可以删除 |

Anthropic 在长期 Agent 的工程实验中，也专门尝试逐个移除原先的辅助机制，验证新模型是否已经能够独立完成对应工作。这一点很值得借鉴。([anthropic.com](https://www.anthropic.com/research/harness-design-long-running-apps))

---

**我认为你下一阶段最值得深入研究的三个方向，按优先级排列如下。**

1. **Harness Engineering** — 怎样让每个新建的项目工作区天然具备可靠的开发和验证能力。
2. **Human ON the Loop** — 怎样让自己从反复纠正 AI，逐步转向改进 AI 的工作方式。
3. **Agent Evals** — 怎样客观判断一个 Bot、一套 Skills、一次规则调整究竟有没有变得更好。

这三件事情做好之后，你才能真正放心地把更多工作交出去，同时保留对技术方向和交付质量的控制。
