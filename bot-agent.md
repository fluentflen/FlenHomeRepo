# Orca AI Coding 协作最佳实践 v2.0

结合我们之前的讨论、Claude、OpenAI、Grok 和 Orca 的工程实践，以及本机的实际验证，我将整套方案重新整理为以下八个部分。

核心理念是：

**协作扁平化，内外循环分离，工程能力项目化，技能依赖自动化，交付结果可验证。**

---

## 一、先理解几个核心概念

| 概念 | 本质 | 解决的问题 |
|---|---|---|
| **LLM** | 智能模型 | 如何理解和推理 |
| **Agent** | 自主决策与执行主体 | 如何完成目标 |
| **Bot** | 具有长期身份和职责的服务 | 谁持续负责这类工作 |
| **Worker** | 被委派具体任务的 Agent | 谁执行本次任务 |
| **Skill** | 可复用的专业知识与工作方法 | 如何专业地完成工作 |
| **Tool** | 实际操作能力 | 能够执行什么操作 |
| **Workspace** | 工作环境 | 在哪里执行 |
| **Memory** | 长期记忆 | 哪些信息需要持续保留 |
| **Workflow** | 工作流程 | 工作按照什么方式推进 |

Bot 和 Agent 属于不同维度。一个现代 AI Bot 本身可以由 Agent 驱动，也可以根据需要委派其他 Agent。

因此，我们应该：

- **按职责划分 Bot。**
- **按任务组织 Agent。**
- **按项目配置 Skills。**
- **按授权开放 Tools。**

---

## 二、Inner Loop 与 Outer Loop

这是我认为最值得借鉴的工程理念。

Grok Bot 官方案例中，外循环 Agent 从 Slack、Notion、GitHub 等渠道收集信息，整理任务后交给 Cursor Cloud Agent 完成内循环开发。([grok.com](https://grok.com/guides/bot/grok-bot-101))

### Inner Loop — 内循环

关注具体工程问题的解决。

```text
理解需求 → 阅读代码 → 设计方案
                       ↓
              编码 → 测试 → 修正
                ↑           │
                └───────────┘
                       ↓
                    交付结果
```

主要由项目 Coding Agent 承担。

### Outer Loop — 外循环

关注任务从产生到最终交付的全过程。

```text
收集信息 → 明确需求 → 确定验收标准
                           ↓
                       安排执行
                           ↓
                       跟踪进度
                           ↓
                    验收、反馈、协调
```

可以由你自己承担，也可以委托 Bot。

| 维度 | Inner Loop | Outer Loop |
|---|---|---|
| 核心目标 | 解决具体问题 | 推动任务完成 |
| 主要上下文 | 代码、架构、测试 | 需求、任务、进度 |
| 交互方式 | 高频、连续 | 异步、事件驱动 |
| 主要能力 | 设计、编码、验证 | 协调、委托、验收 |
| 主要承担者 | 项目 Agent | 人或 Bot |

**当你亲自参与开发时，你自己就承担了大部分 Outer Loop，完全可以直接使用项目 Agent。**

---

## 三、整体架构采用扁平化设计

```text
                            你
                             │
          ┌──────────────────┼──────────────────┐
          ▼                  ▼                  ▼
      项目 Agent          MyPoteto           supperBot
       工程执行            技术负责人          调度助手

       需求讨论            架构设计            任务委托
       编码实现            独立评审            进度跟踪
       测试调试            跨项目协调          结果汇总
       性能优化            技术决策            异步反馈
```

三个平行入口，按需直接选择。

### 推荐的交互路径

```text
✅ 人 → 项目 Agent
✅ 人 → MyPoteto
✅ 人 → supperBot
```

委托后台开发时：

```text
✅ 人 → supperBot → 项目 Worker
```

尽量避免：

```text
❌ 人 → supperBot → MyPoteto → 项目 Worker
```

多层转交容易产生重复规划、上下文损失、等待时间和额外的 Token 消耗。

### 判断是否需要增加一个 Bot

问自己：

> 如果去掉这个 Bot，我需要额外承担什么工作？

如果答案是信息收集、持续跟踪、跨项目协调、独立验收，那么这个 Bot 有价值。

如果只是需要自己再说一遍需求，就可以省掉这一层。

---

## 四、什么时候直接使用项目 Agent

**默认优先直接进入项目。**

判断依据主要是你希望如何参与工作，以及需要多少额外协调。

| 工作场景 | 推荐入口 |
|---|---|
| 阅读、理解项目代码 | 项目 Agent |
| 需求还不明确，需要持续讨论 | 项目 Agent |
| 修改 Bug、开发功能 | 项目 Agent |
| 本地调试、性能优化 | 项目 Agent |
| 大型但局限于单项目的功能 | 项目 Agent |
| 已有开发会话的补充需求 | 原项目 Agent |
| 独立审查刚完成的代码 | MyPoteto |
| 多个项目的架构设计 | MyPoteto |
| 数据库迁移、重大变更评审 | MyPoteto |
| 我去开会，帮我安排开发 | supperBot |
| 多个独立需求同时推进 | supperBot |
| 跟踪多个任务的完成情况 | supperBot |
| 技能安装、升级、维护 | SkillMaster |
| 管理汇报、项目周报 | WindBot |

**任务复杂度并不决定是否需要 Bot，协作成本和委托需求才是关键。**

### 同一个需求，不同的交互方式

下面可以分别切换协作入口和工程技能体系，观察两者如何独立变化。

---

## 五、Skills 管理最佳实践

### 5.1 一个项目，一套主工程体系

| 技能体系 | 主要特点 | 建议使用场景 |
|---|---|---|
| **pstack** | 工程原则、任务流程、严格验证 | 复杂后端、可靠性要求高的项目 |
| **Matt Pocock** | 需求澄清、领域建模、TDD | 业务系统、领域设计、长期演进 |
| **Addy Osmani** | 规范驱动、工程质量、性能、UI | 前端、产品工程、用户体验 |

以上场景是针对你的选型建议，三套体系都可以应用于其他类型的项目。

我们的使用约定：

- 一个项目默认采用一套完整工程体系。
- 允许借用其他体系的个别独立技能。
- 避免同时启用多个完整规划流程。
- 同名技能默认使用主体系的版本。
- 未指定体系时保留项目既有工作方式。

我们已经在本机发现 pstack 和 Matt 都包含 `tdd`、`teach`。Codex 官方也说明，同名技能不会自动合并，可能同时出现在技能选择器中。([learn.chatgpt.com](https://learn.chatgpt.com/docs/build-skills))

### 5.2 技能集中维护，按项目分发

```text
                    SkillMaster
                    版本与维护
                         │
                     MySkillHub
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
        pstack          Matt           Addy
          │              │              │
          ▼              ▼              ▼
        项目 A          项目 B          项目 C
          │              │              │
       Worktree       Worktree       Worktree
```

推荐的四层存储结构：

| 层级 | 位置 | 内容 |
|---|---|---|
| 技能源仓库 | `MySkillHub` | 原始技能、适配版本、版本管理 |
| 用户全局 | `~/.agents/skills/` | Orca、Playwright、Wind 等通用工具 |
| 项目级 | `<repo>/.agents/skills/` | 项目工程体系、业务专项技能 |
| Bot 私有 | `<bot>/skills/` | Bot 自己的专属工作流程 |

### 5.3 Bot 需要安装哪些技能

| Bot | 推荐持有的能力 |
|---|---|
| supperBot | 调度、任务跟踪，可以保持零私有技能 |
| MyPoteto | 架构评估、风险分析、独立验收 |
| SkillMaster | 技能来源、安装、升级、兼容性检查 |
| WindBot | 项目汇总、管理汇报、信息脱敏 |

MyPoteto、MyMatt、MyAddy 将来可以考虑合并为一个名称中立的技术负责人 `CodBot`，让项目决定使用哪套工程方法。

这是后续建议，目前没有执行合并。

---

## 六、Skills 自动安装与 Worktree 管理

**这是本次总结新增的重点。**

建议将外部 Skills 视为项目开发依赖，像管理 NuGet、npm 依赖一样管理技能版本。

### 6.1 推荐的项目结构

```text
Project/
├── AGENTS.md                 工程规则
├── orca.yaml                 工作区自动初始化
├── skills-lock.json          技能依赖与版本锁定
├── .gitignore
│
├── .agents/
│   └── skills/               项目实际使用的技能
│
├── src/
└── tests/
```

OpenAI 自己维护 Agents SDK 项目时，也采用项目级 `AGENTS.md`、`.agents/skills/` 和验证脚本相结合的方式。([developers.openai.com](https://developers.openai.com/blog/skills-agents-sdk))

### 6.2 自动初始化流程

```text
      你手动创建 Worktree       Bot 创建 Worktree
                │                    │
                └─────────┬──────────┘
                          ▼
                    创建 Worktree
                          │
                    读取 orca.yaml
                          │
                    执行 Setup Hook
                          │
                  读取 skills-lock.json
                          │
                  恢复对应版本的 Skills
                          │
                     安装并校验成功
                          ▼
                   启动 Coding Agent
                          │
                     读取 AGENTS.md
                          │
                   按项目工程体系工作
```

### 6.3 推荐配置

项目根目录 `orca.yaml` 示例：

```yaml
scripts:
  setup: |
    npx --yes skills@1.12.2 install --agent codex --frozen-lockfile

setupAgentStartupPolicy: wait-for-setup
```

其中两个关键配置分别控制：

- `--frozen-lockfile` 按锁文件恢复并校验技能，禁止自动修改锁文件。
- `wait-for-setup` 等待初始化成功后再启动 Agent。

Orca 和 Vercel Skills CLI 已经提供这些能力。还需要在 Orca 仓库设置中启用 Setup，并允许经过审核的 YAML 命令执行。([orca.dev](https://orca.dev/docs/model/orca-yaml))

### 6.4 三种分发方式

| 方式 | 优点 | 局限 | 推荐场景 |
|---|---|---|---|
| Git 直接提交 | 简单、离线、版本一致 | 增加仓库内容 | 项目自有技能 |
| `.worktreeinclude` | 无需重复下载、独立副本 | 依赖主工作区已有文件 | 当前单机环境 |
| Setup + Lockfile | 自动恢复、可追溯、便于升级 | 需要安装环境和技能源 | 长期标准方案 |

`.worktreeinclude` 可以复制主工作区已经存在且被 Git 忽略的技能目录，适合你当前的本机使用场景。([orca.dev](https://orca.dev/docs/model/orca-yaml))

### 6.5 安装、发现、使用是三个不同阶段

| 阶段 | 判断标准 |
|---|---|
| 安装成功 | 技能文件存在，版本与校验值符合预期 |
| 发现成功 | 新 Agent 会话可以识别技能 |
| 使用成功 | 实际任务中选择并执行了适用技能 |
| 交付成功 | 业务行为与测试证据满足验收要求 |

例如，pstack 项目可以在 `AGENTS.md` 中约定使用 `poteto-mode` 入口，Addy 项目可以约定使用 `using-agent-skills`。

Codex 支持显式调用和隐式选择，安装完成并不保证每项技能都会自动触发。([learn.chatgpt.com](https://learn.chatgpt.com/docs/build-skills))

### 6.6 Worktree 生命周期

| 情况 | 处理规则 |
|---|---|
| 新功能 | 默认从目标 `dev` 创建独立 Worktree |
| 同一功能追加需求 | 复用原 Worktree 和会话 |
| 测试失败、修复问题 | 继续原 Worker |
| 多个独立功能 | 分别隔离 Worktree |
| 只读查询 | 保持现场，不切换分支 |
| 独立盲审 | 新会话，避免原有结论影响 |
| 旧 Worktree | 单独核对技能是否已经初始化 |

---

## 七、Bot 派工最佳实践

### 7.1 一个任务，一个规划者

避免下面这种情况：

```text
supperBot 制定计划
        ↓
MyPoteto 再次制定计划
        ↓
项目 Agent 加载 pstack 再制定计划
```

推荐的职责划分：

| 角色 | 决定什么 |
|---|---|
| 人 | 业务目标、优先级、授权 |
| Bot | 委托对象、工作区、交付要求 |
| AGENTS.md | 项目长期工程约束 |
| Skills | 专业执行方法 |
| 项目 Agent | 本次具体实现方案和执行步骤 |

### 7.2 标准派工任务书

```markdown
# 任务：[功能或修复简称]

## 1. 目标
- 业务背景
- 当前问题
- 期望行为

## 2. 工作区与边界
- 项目、工作区、基线
- 允许修改的范围
- 禁止修改的范围
- 授权范围

## 3. 工程要求
- 遵循项目现有工程规范。
- 自主选择适用的方法和技能。
- 保留无关改动，避免扩大范围。
- 需要额外授权时及时提出。

## 4. 验收标准
- 可验证的业务行为
- 异常及边界条件
- 相关功能保持正常

## 5. 交付证据
- 问题原因及解决方案
- 实际改动摘要
- 修复前后行为对比
- 测试命令、关键输出及退出码
- 关联回归结果
- 未验证事项与剩余风险
```

日常派工不附带：

- Bot 私有技能绝对路径
- 固定的 pstack 技能清单
- 每个技能的执行顺序
- 强制性的技能使用台账
- 预先指定的详细实现方案

技能体系专项验收、重大风险变更可以另外增加过程证据要求。

### 7.3 如何判断派工模板设计合理

> 将项目的 pstack 替换为 Matt 或 Addy，这份派工任务书是否仍然成立？

如果成立，说明调度职责和工程方法之间已经实现了较好的解耦。

---

## 八、知识与配置应该存放在哪里

| 信息 | 维护位置 |
|---|---|
| Bot 的职责和行为边界 | `SOUL.md` |
| 用户的长期偏好 | `MEMORY.md` |
| 项目架构与工程约束 | `AGENTS.md` |
| 可复用的专业工作方法 | `SKILL.md` |
| 技能原始版本及适配版本 | `MySkillHub` |
| 项目依赖哪些技能 | `skills-lock.json` |
| Worktree 自动初始化 | `orca.yaml` |
| 本次需求及验收标准 | 派工任务书 |
| 工作进度及待决事项 | Orca Items |
| 周期任务及事件触发 | Orca Automations |

核心原则是让知识存放在最接近使用者的位置。

---

## 九、当前落地情况

| 事项 | 状态 |
|---|---|
| 三个平行交互入口 | ✅ 已调整 |
| supperBot 直接派工项目 Codex | ✅ 已调整 |
| MyPoteto 按需承担技术负责人职责 | ✅ 已调整 |
| 一个任务只有一个规划者 | ✅ 已调整 |
| 派工取消技能路径和加载模板 | ✅ 已调整 |
| 一个项目默认一套工程体系 | ✅ 已记录 |
| 私有技能通过显式路径使用 | ✅ 已实测，属于旧方案 |
| 同一个 Worker 续派并调整技能 | ✅ 已实测 |
| MySkillHub 统一维护三套工程体系 | 待实施 |
| 项目级技能版本锁定 | 待实施 |
| Worktree 自动安装技能 | 待实施 |
| 手动开发与 Bot 派工技能一致性 | 待实测 |
| Wind 共享技能解除对 Bot 目录的依赖 | 待实施 |

另外，本机 Node.js 当前仍关闭了 TLS 证书校验，建议在正式启用联网自动安装之前解决这一问题。

---

## 十、最终提炼的十条原则

| 原则 | 含义 |
|---|---|
| **Direct First** | 能直接在项目完成，就直接完成 |
| **Inner / Outer Loop** | 工程执行与任务协调分离 |
| **Flat Architecture** | 交互入口平行，减少中间转交 |
| **One Planner** | 一个任务只有一个主要规划者 |
| **One Project, One Workflow** | 一个项目默认一套工程体系 |
| **Project-owned Skills** | 工程能力跟随项目 |
| **Versioned Dependencies** | 技能依赖可追溯、可恢复 |
| **Automatic Setup** | 创建工作区时自动准备开发环境 |
| **Context Continuity** | 同一任务保持上下文连续 |
| **Evidence-based Acceptance** | 用实际行为和验证证据验收 |

---

**最终，我们希望达到这样一种状态：**

你进入任何一个项目，无论手动打开 Codex，还是通过 Bot 创建 Worktree，项目都能自动准备好自己的工程能力。

你无需关心技能安装细节，也无需反复提醒 Agent 使用哪套工程方法。

**人负责目标，Bot 负责协调，Agent 负责决策与执行，Skills 提供方法，项目承载工程能力。**

这就是我目前最推荐的 Orca 协作架构。

------------
Task-oriented（面向任务）：直接找项目 Agent。
Responsibility-oriented（面向职责）：交给 supperBot。
Independent Review（独立评审）：找 MyPoteto。
以后决定是否使用 Bot 时，只需要问自己一个问题：

如果去掉 Bot，这件事情还有哪些工作必须由我亲自持续跟进？
