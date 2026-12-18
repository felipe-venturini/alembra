<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — Obsidian 的 AI 第二大脑（Claude Code、Codex 及任何支持 AGENTS.md 的智能体）

**把你的 AI 智能体变成主动的第二大脑：会议纪要、任务、每日简报和决策，以纯 Markdown 保存在你自己的 Obsidian 库中。**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 其他语言: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **文档与指南** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **网站** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ 现已更名为 Alembra。** 同一个插件，新名字（v2.0.0）。已经在用 Mind++？你的库无需任何改动，安装会自动迁移；参见[从 Mind++ 升级](#alembra-2)。

**Alembra 是一个免费、开源的 Obsidian AI 第二大脑插件。** 它适用于 [Claude](https://claude.ai/download)（桌面应用和 Claude Code）、[OpenAI Codex](https://developers.openai.com/codex)，以及任何读取 [`AGENTS.md`](https://agents.md) 和 [Agent Skills](https://agentskills.io) 的智能体，例如 Cursor、GitHub Copilot、Gemini CLI 等。它把会议整理成结构化笔记，按客户和项目跟踪你的承诺，每天早上给你简报、每周给你回顾，把决策记录为 ADR，并把业务问题交给 68 个只读专家处理。所有内容都以 Markdown 形式保存在属于你的 [Obsidian](https://obsidian.md) 库中：没有数据库，没有厂商锁定，插件也不会把你的数据发送到任何地方。

**下载 → [最新版本](https://github.com/felipe-venturini/alembra/releases/latest)** · **安装到 → [Claude 插件目录](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [其他智能体](#other-agents)**

| **2,800+** | **100+** | **0** | **600,000+** |
|:---:|:---:|:---:|:---:|
| 次安装 | 个组织 | 次卸载（截至目前） | 次加载，零错误 |

<sub>数据来自 Claude 插件分析，2026 年 9 月 20 日至 12 月 16 日。</sub>

---

## 第一次接触？从这里开始。

**Obsidian** 是一款免费应用（[obsidian.md](https://obsidian.md)），它读取你电脑上一个装有 `.md`（Markdown）文本文件的文件夹，并把它显示成美观、相互链接的笔记本。因为一切都是纯文本，**你的笔记永远属于你**：没有订阅费，也不怕厂商倒闭。

**AI 智能体**（Claude：[claude.ai/download](https://claude.ai/download) 或命令行 `claude`；Codex：ChatGPT 桌面应用或命令行 `codex`；或其他智能体）可以读写你电脑上的文件。安装 Alembra 后，智能体会学会一套在这个文件夹里整理笔记的方法：当你说“我和张三开了个会”，它会写好会议纪要、提取任务并更新你的待办清单。

**你不需要是开发者。** 不需要懂 Git，也不需要懂 YAML。Alembra 负责结构，你只需和智能体对话。

> 💡 **什么是“终端”？** 就是输入命令的应用：macOS 上叫 **终端（Terminal）**，Windows 上叫 **PowerShell**。看到下面的代码块时，复制它，粘贴到终端里，然后按回车。如果你只用桌面应用（Claude 或 ChatGPT），几乎用不到它。

---

## 为什么选择 Alembra？

- **没有厂商锁定**：你的数据是 `.md` 文件，任何编辑器都能打开
- **没有模型锁定**：同一个库可用于 Claude、Codex 以及任何兼容 `AGENTS.md` 的智能体
- **默认隐私**：一切都留在你电脑上的文件夹里
- **原生 Obsidian 体验**：带类型的属性、现成的 **Bases** 视图（会议、决策、想法、按客户）、模板，以及 **Tasks/Dataview** 格式的任务
- **AI 处理，你来确认**：未经你同意，不会移动或删除任何内容
- **主动提醒**：无需询问，就会提示逾期任务和久未联系的客户
- **多语言**：你用什么语言写，它就用什么语言工作

---

## 支持的平台

| 平台 | 工作方式 | 安装 |
|------|------|------|
| **Claude desktop** | 插件（13 个技能 + 68 个子智能体） | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | 通过插件市场安装（技能 + 子智能体） | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | 通过插件市场安装（技能）+ 68 个 Codex 原生智能体 | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

库通过一个 **`AGENTS.md`** 文件进行配置，这是大多数智能体都会读取的开放标准；另有一个只有一行的 `CLAUDE.md` 导入它，让 Claude 加载同样的指令。

---

## 实际效果

你粘贴一段转录稿（或者只说一句 *“我和 ACME 开了个会，讨论第一季度发布：预算批了，Ana 周五前发修订计划”*）。Alembra 会写三样东西：

**1. 会议纪要** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

```markdown
---
title: 2026-12-17 Q1 launch kickoff
date: 2026-12-17
type: meeting
client: "[[ACME]]"
tags: [meeting, acme]
participants: [Me, Ana Souza (ACME)]
---
# 2026-12-17 — Q1 launch kickoff
> Meeting with [[ACME]]. [[Tasks ACME]] updated with 1 action.

## Decisions
- Q1 launch budget approved.
## Next steps
- [ ] Send the revised launch plan [owner:: Ana] 📅 2026-12-19
```

**2. 任务清单** — `Tasks ACME.md` 新增一行 `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`，采用 Obsidian **Tasks** 插件能识别的格式。

**3. 客户仪表盘** — `ACME.md` 更新为 *最近一次会议：[[2026-12-17 Q1 launch kickoff]]*，其中嵌入的 **Bases** 表格会列出 ACME 的所有会议和决策。

第二天早上，说一句 *“brief”*，就能看到日程、逾期事项，以及 Ana 的计划周五到期。

---

## 5 分钟快速上手

### 1. 安装工具

| 工具 | 作用 | Link |
|------|------|------|
| **AI 智能体（必需）** | 运行插件，任选其一 | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | 以可视化方式浏览你的笔记（强烈推荐） | [obsidian.md](https://obsidian.md) |
| **同步（可选）** | 备份并随处访问：[Obsidian Git](https://github.com/Vinzent03/obsidian-git)、Google Drive、iCloud、OneDrive 或 Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. 选择库的位置

在电脑上选一个文件夹。所有笔记、会议和决策都会保存在这里。

- **最简单**：创建一个文件夹，例如 `~/Documents/Alembra`
- **自动云备份**：把它建在同步文件夹里（`~/Google Drive/Alembra`、`~/OneDrive/Alembra`、`~/Dropbox/Alembra` 或 iCloud Drive）
- **进阶用户**：用 [Obsidian Git](https://github.com/Vinzent03/obsidian-git) 把库版本化到私有 GitHub 仓库

### 3. 安装 Alembra 插件

<a id="claude-desktop-app"></a>
#### Claude 桌面应用

**推荐 — 从 Claude 官方插件目录安装：**打开 **[Claude 插件目录中的 Alembra](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)**，点击**安装**。更新会自动推送。

**方式 1：通过文件安装**

1. 下载文件 [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. 打开 Claude → **设置** → **插件**
3. 把 `.plugin` 文件拖进面板（或点击 **从文件安装**）

**方式 2：通过插件市场（可接收更新）：** 在 Claude → **设置** → **插件** 中，用下面的网址添加插件市场 `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

在 Claude Code（v2.1.275+）中，一步完成：

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

或在终端中：

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

重启 Claude Code（输入 `/quit` 后重新打开）。

<a id="codex"></a>
#### Codex (CLI)

粘贴到终端：

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

或者，添加插件市场后，在 Codex 中用 `/plugins` 安装。

**Codex 桌面应用（ChatGPT / Codex）：** 桌面应用与命令行共用插件配置（`~/.codex`）。在终端里运行一次上面的两条命令，重启应用，Alembra 就会出现在 **插件** 中。可以用自然语言或 `@alembra` 提及来使用这些技能。

<a id="codex-agents"></a>
##### 在 Codex 中安装 68 个专家智能体（推荐）

Codex 插件只安装技能，不安装智能体，所以 Alembra 在 [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents) 中提供了 Codex 原生格式的智能体。任选一种方式：

- **自动：** 在你的库中对 Codex 说 **“设置我的第二大脑”**，并接受安装智能体的提议。设置程序会把它们复制到库的 `.codex/agents/`。
- **手动，仅当前库** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **手动，所有项目：** 把同样的文件复制到 `~/.codex/agents/`。
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

没有插件缓存？运行 `git clone https://github.com/felipe-venturini/alembra.git`，然后从 `alembra/integrations/codex/agents/` 复制。重启 Codex 并问 *“你能使用哪些 Alembra 智能体？”*，应该能看到 `vault-researcher` 之类的名字。即使没有这些文件，Alembra 在 Codex 中也能用通用子智能体正常工作。

<a id="other-agents"></a>
#### Gemini CLI

Alembra 是一个 [Gemini CLI 扩展](https://geminicli.com/docs/extensions/)（也收录在[扩展库](https://geminicli.com/extensions/)中）。在终端中（不要在 Gemini 会话内）运行：

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

确认提示后，在你的 vault 文件夹中启动 Gemini CLI（`cd ~/Documents/Alembra && gemini`）。用 `/extensions list` 检查（应看到 **alembra** 和 13 个 skills），然后说 **“set up my second brain”**。

- **更新：**`gemini extensions update alembra`（或安装时加 `--auto-update`）。
- **包含：**13 个 skills、一个让 Gemini 读取 vault 中 `AGENTS.md` 的上下文文件，以及作为只读子智能体的 68 位专家。
- **Vault 指令：**Gemini CLI 默认读取 `GEMINI.md` 而不是 `AGENTS.md`。设置流程会提议创建一行内容为 `@AGENTS.md` 的 `GEMINI.md`。
- **卸载：**`gemini extensions uninstall alembra`。你的笔记不会被改动。

#### Cursor、Copilot、Gemini CLI 及其他智能体

任何兼容 [Agent Skills](https://agentskills.io) 的智能体都能直接使用 Alembra 的技能：

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

技能文件夹的位置请查看你所用智能体的文档。

### 4. 在库文件夹中打开智能体

- **桌面应用（Claude、ChatGPT/Codex）：** 选择第 2 步的文件夹作为项目文件夹。
- **命令行（`claude`、`codex`）：** 进入该文件夹（`cd ~/Documents/Alembra`），在那里运行 `claude` 或 `codex`。

### 5. 运行设置

对你的智能体说：

> **"设置我的第二大脑"**

设置程序会询问你的背景（客户、产品、工具），创建文件夹，写入个性化的 **`AGENTS.md`**（以及 `CLAUDE.md` 桥接文件），创建 Obsidian Bases 视图和模板，并提议安排每日简报和每周回顾。

### 6. 开始使用

- 每天早上说 **“brief”** → 当天日程、逾期任务和待跟进事项
- 每次通话后说 **“我和 X 开了个会”** → 智能体写好纪要并更新你的任务
- 每周五说 **“weekly review”** → 智能体汇总这一周

---

## 插件包含什么

### 13 个技能

技能遵循开放的 [Agent Skills](https://agentskills.io) 格式，可在上述所有平台上运行。

| Skill | 作用 | 示例 |
|------|------|------|
| `setup-alembra` | 从零搭建你的库（或升级已有的库） | “设置我的第二大脑” |
| `user-profile` | 保存你的职业和个人资料 | “更新我的资料” |
| `new-meeting` | 把转录稿或笔记整理成带任务的纪要 | “我和 X 开了个会” |
| `meeting-prep` | 准备会议：最近纪要、任务、议题 | “帮我准备和 X 的会议” |
| `capture-idea` | 快速记录想法，自动分类 | “记一下：……” |
| `new-decision` | 记录一项决策（ADR） | “记录一个决策” |
| `knowledge-search` | 在库中搜索，给出综合答案和来源 | “我对 X 了解多少？” |
| `stakeholder-update` | 为客户或项目生成状态报告 | “X 的进展” |
| `daily-brief` | 早间简报：日程、逾期、跟进 | “brief” |
| `weekly-review` | 周五总结：已完成、有风险、下一步 | “weekly review” |
| `process-inbox` | 整理没有归属的文件，需你确认 | “处理收件箱” |
| `process-meeting-emails` | Gemini / Fireflies / Otter 邮件 → 会议纪要 | “处理会议邮件” |
| `specialist` | 把问题交给专家，并由评审智能体裁决 | “/specialist marketing ……” |

### 68 个智能体

智能体是自主、只读的子进程。Claude Code 以原生子智能体方式运行它们；在 Codex 中可安装为原生智能体（见上文）；在其他平台上，`specialist` 和 `knowledge-search` 技能会以通用子智能体或在对话中直接运行它们。

| 智能体 | 作用 | 何时使用 |
|------|------|------|
| `vault-researcher` | 读取大量文件而不挤占对话 | 当 `knowledge-search` 找到超过 15 个文件时 |
| `vault-auditor` | 库健康检查 | 按需或每周 |
| `specialist-judge` | 裁判：挑选专家并整合他们的报告 | 通过 `specialist` |
| `marketing-*` | BI、媒介、SEO、社交、策划、客户服务、创意、制作、运营 | `specialist marketing` |
| `tech-*` | 工程与基础设施 | `specialist tech` |
| `finance-*` | 财务管控与财务运营 | `specialist finance` |
| `hr-*` | 人力资源：CHRO、HRBP、招聘、培训、文化 | `specialist hr` |
| `dp-*` | 人事行政：薪资、福利 | `specialist dp` |
| `legal-*` | 法律顾问与合规（DPO/LGPD） | `specialist legal` |
| `admin-*` | 行政与设施管理 | `specialist admin` |

### 定时任务

设置程序会提议用你所用平台的定时功能，或一行现成的 cron 命令（`claude -p` / `codex exec`）来安排它们：

| 任务 | 何时使用 | Skill |
|------|------|------|
| Daily brief | 工作日 8:00 | `daily-brief` |
| Weekly review | 周五 17:00 | `weekly-review` |
| 会议邮件 | 每 2 小时 | `process-meeting-emails` |
| 库审计 | 周一 9:00 | `vault-auditor` |

---

## 你的库是怎样组织的

Alembra 会创建并维护这个结构，智能体知道每样东西该放在哪里。

```
AGENTS.md               ← 库的指令，任何智能体都会读取
CLAUDE.md               ← 给 Claude 的一行桥接（@AGENTS.md）
clients/{client}/       ← 每个客户一个文件夹
  {Client}.md           ← 仪表盘：联系人、项目、状态（+ Bases 视图）
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← 参考资料
  Tasks {Client}.md     ← 未完成任务
products/               ← 你的产品（如有）
operational/            ← 内部工作、配置
personal/               ← 个人项目和目标
shared/                 ← 模板、Bases 视图（.base）、附件
inbox/                  ← 暂无归属的内容
archive/                ← 已结束的内容：移到这里，永不删除
```

> 💡 **在 Obsidian 中：** 打开 `shared/bases/Meetings.base`，以表格查看所有会议。安装社区插件 **Tasks**，让任务中的 `📅` 截止日期可用于筛选和提醒。

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## 从 Mind++（1.x）升级到 Alembra 2.0

Mind++ 在 v2.0.0 中更名为 **Alembra**。它是同一个插件：相同的技能、智能体和库格式。**你的笔记无需任何改动。** 名为 `Mind++` 的文件夹、`# Mind++ — vault instructions` 标题或名为 `mind-plus-plus-*` 的定时任务都会继续正常工作。

- **Claude Code 和 Claude 应用（通过市场安装）：** 市场会告知 `mind-plus-plus` 已更名为 `alembra`，下次更新市场时安装和设置会自动迁移。想立即迁移：`claude plugin marketplace update felipe-venturini`，然后 `/reload-plugins` 或重启。
- **Claude 应用（`.plugin` 文件安装）：** 安装 [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)，再移除 Mind++，避免技能重复出现。
- **Codex：** `mind-plus-plus@felipe-venturini` 会停留在 1.3.0，因为 Codex 不支持重命名：它继续可用，但不再更新。要获取 2.0 及以后的版本：`codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`。
- **其他智能体（git clone）：** 仓库已迁至 `felipe-venturini/alembra`，GitHub 会重定向旧地址。`git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- 带命名空间的命令改为 `/alembra:daily-brief`（原为 `/mind-plus-plus:daily-brief`）。自然语言请求不变。设置技能现名为 `setup-alembra`；`setup-mind-plus-plus` 在 2.x 中保留为别名。
- 看到 `Plugin "mind-plus-plus" not found in marketplace`？说明你的 Claude Code 版本早于重命名支持：请升级，或运行 `claude plugin uninstall mind-plus-plus@felipe-venturini` 和 `claude plugin install alembra@felipe-venturini`。

---

## 从 1.2.x 升级（CLAUDE.md → AGENTS.md）

**不会有任何东西损坏。** v1.3.0 之前创建的库把指令保存在 `CLAUDE.md` 中，所有技能都会继续读取它。若要让 Codex 和其他智能体也能使用你的库，请更新插件，再说一次 **“设置我的第二大脑”**。设置程序会*提议*（绝不强制）把你的 `CLAUDE.md` 复制为新的 `AGENTS.md`，把 `CLAUDE.md` 保留为 `@AGENTS.md` 桥接，并在 `archive/CLAUDE.pre-1.3.0.md` 保存一份备份。

---

## 隐私

一切都留在你的电脑上。Alembra 不会把你的数据发送到任何地方。只有你选择的模型提供商和你启用的连接器（例如 Gmail 或 Google 日历）会参与，而且它们都是可选的。你的个人资料保存在库中的隐藏文件夹 `.auto-memory/` 里。

---

## 常见问题

**它只支持 Claude，还是也支持 Codex/ChatGPT？** 都支持，也支持 Cursor、Copilot、Gemini CLI 以及其他兼容 `AGENTS.md` 的智能体。

**免费吗？** 是的，MIT 许可。你只需为已在使用的 AI 智能体付费。

**需要会 Markdown 吗？** 不需要，智能体会替你写。

**不用 Obsidian 可以吗？** 可以，只需要那个文件夹，但强烈推荐使用 Obsidian。

**支持中文吗？** 支持。在设置时说明你的语言，智能体就会用它来写。为了可移植性，文件夹名称保持英文。

**我已经在 Claude 上用 Alembra 了，升级会破坏我的库吗？** 不会。参见 [从 1.2.x 升级](#upgrading)。

更多问题见 [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ)。

---

## 致谢

**共同作者：** [Felipe Venturini](https://github.com/felipe-venturini) 和 [sioux1to1](https://github.com/sioux1to1)。灵感来自 [Obsidian](https://obsidian.md) 社区，基于开放标准构建：[AGENTS.md](https://agents.md)、[Agent Skills](https://agentskills.io) 和 [Agent Plugins](https://agent-plugins.org)。

---

## 路线图

- 演示视频和库在 Obsidian 中的截图
- 为 BI 专家接入实时数据（`~~analytics` 连接器）
- 更多专家领域和翻译：[提出建议](https://github.com/felipe-venturini/alembra/issues/new/choose)

已发布的内容请看 [未关闭的 issue](https://github.com/felipe-venturini/alembra/issues) 和 [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md)。

---

## 参与贡献

Alembra 是开源项目（MIT）。问题和建议 → [提交 issue](https://github.com/felipe-venturini/alembra/issues)。代码 → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md)。如果 Alembra 对你有帮助，在 GitHub 上点一个 ⭐ 能让更多人发现它。

🙌 **第一次贡献？** 从标记为 [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) 或 [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) 的 issue 开始。翻译或新增一位专家都是很好的第一个 pull request，而且都不需要写代码。

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## 许可证

MIT：可自由使用、修改、分发和商用。参见 [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)。
