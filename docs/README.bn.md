<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — Obsidian-এর জন্য AI সেকেন্ড ব্রেইন (Claude Code, Codex এবং যেকোনো AGENTS.md এজেন্ট)

**আপনার AI এজেন্টকে একটি সক্রিয় সেকেন্ড ব্রেইনে পরিণত করুন: মিটিং নোট, কাজ, প্রতিদিনের ব্রিফিং আর সিদ্ধান্ত, সব আপনার নিজের Obsidian vault-এ সাধারণ Markdown হিসেবে সংরক্ষিত।**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 যেসব ভাষায় পাওয়া যায়: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **ডকুমেন্টেশন ও গাইড** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **ওয়েবসাইট** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++-এর নাম এখন Alembra।** একই প্লাগইন, নতুন নাম (v2.0.0)। আগে থেকেই Mind++ ব্যবহার করছেন? আপনার vault-এ কোনো পরিবর্তন লাগবে না এবং ইনস্টলেশন নিজে থেকেই স্থানান্তরিত হয়; দেখুন [Mind++ থেকে আপগ্রেড](#alembra-2)।

**Alembra হলো Obsidian-এর জন্য একটি বিনামূল্যের, ওপেন-সোর্স AI সেকেন্ড ব্রেইন প্লাগইন।** এটি [Claude](https://claude.ai/download) (ডেস্কটপ অ্যাপ ও Claude Code), [OpenAI Codex](https://developers.openai.com/codex) এবং [`AGENTS.md`](https://agents.md) ও [Agent Skills](https://agentskills.io) পড়ে এমন যেকোনো এজেন্টের সঙ্গে কাজ করে: Cursor, GitHub Copilot, Gemini CLI এবং আরও অনেক। এটি মিটিংকে গোছানো নোটে পরিণত করে, প্রতিটি ক্লায়েন্ট ও প্রজেক্টে আপনার প্রতিশ্রুতির হিসাব রাখে, প্রতিদিন সকালে ব্রিফিং আর প্রতি সপ্তাহে রিভিউ দেয়, সিদ্ধান্তগুলো ADR হিসেবে লিখে রাখে এবং ব্যবসায়িক প্রশ্ন 68 জন শুধু-পড়া বিশেষজ্ঞের কাছে পাঠায়। সবকিছু আপনার নিজের [Obsidian](https://obsidian.md) vault-এ Markdown হিসেবে থাকে: কোনো ডেটাবেস নেই, কোনো কোম্পানির ওপর নির্ভরতা নেই, আর প্লাগইন আপনার ডেটা কোথাও পাঠায় না।

**ডাউনলোড → [সর্বশেষ রিলিজ](https://github.com/felipe-venturini/alembra/releases/latest)** · **যেখানে ইনস্টল করবেন → [Claude প্লাগইন ডিরেক্টরি](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [অন্যান্য এজেন্ট](#other-agents)**

| **2,800+** | **100+** | **0** | **600,000+** |
|:---:|:---:|:---:|:---:|
| ইনস্টল | প্রতিষ্ঠান | আনইনস্টল এখন পর্যন্ত | লোড, শূন্য ত্রুটি |

<sub>Claude প্লাগইন অ্যানালিটিক্স, 20 সেপ্টেম্বর – 16 ডিসেম্বর 2026।</sub>

---

## আগে কখনো ব্যবহার করেননি? এখান থেকে শুরু করুন।

**Obsidian** একটি বিনামূল্যের অ্যাপ ([obsidian.md](https://obsidian.md)), যা আপনার কম্পিউটারে `.md` (Markdown) টেক্সট ফাইলের একটি ফোল্ডার পড়ে সুন্দর, পরস্পর-সংযুক্ত নোটবুকের মতো দেখায়। সবকিছু সাধারণ টেক্সট বলে **আপনার নোট চিরকাল আপনারই থাকে**: কোনো সাবস্ক্রিপশন নেই, হারিয়ে যেতে পারে এমন কোনো কোম্পানিও নেই।

**AI এজেন্ট** (Claude: [claude.ai/download](https://claude.ai/download) বা কমান্ড লাইন `claude`; Codex: ChatGPT ডেস্কটপ অ্যাপ বা কমান্ড লাইন `codex`; বা অন্য কোনো) আপনার কম্পিউটারে ফাইল পড়তে ও লিখতে পারে। Alembra ইনস্টল করলে এজেন্ট ওই ফোল্ডারে নোট সাজানোর একটি নির্দিষ্ট পদ্ধতি শিখে নেয়: আপনি যখন বলেন "রাহুলের সঙ্গে আমার একটা মিটিং হয়েছে", তখন সে মিটিং নোট লেখে, কাজগুলো আলাদা করে এবং আপনার কাজের তালিকা আপডেট করে।

**ডেভেলপার হওয়ার দরকার নেই।** Git বা YAML জানার দরকার নেই। কাঠামো Alembra সামলায়; আপনি শুধু এজেন্টের সঙ্গে কথা বলেন।

> 💡 **"টার্মিনাল" কী?** এটি সেই অ্যাপ যেখানে কমান্ড টাইপ করা হয়: macOS-এ **Terminal**, Windows-এ **PowerShell**। নিচে কোনো কোড ব্লক দেখলে সেটি কপি করে টার্মিনালে পেস্ট করুন এবং Enter চাপুন। আপনি যদি শুধু ডেস্কটপ অ্যাপ (Claude বা ChatGPT) ব্যবহার করেন, তাহলে এটি খুব কমই লাগবে।

---

## কেন Alembra?

- **কোনো কোম্পানির ওপর নির্ভরতা নেই**: আপনার ডেটা `.md` ফাইল, যেকোনো এডিটরে খোলা যায়
- **কোনো মডেলের ওপর নির্ভরতা নেই**: একই vault Claude, Codex এবং যেকোনো `AGENTS.md`-সামঞ্জস্যপূর্ণ এজেন্টে চলে
- **ডিফল্টভাবে ব্যক্তিগত**: সবকিছু আপনার কম্পিউটারে, আপনার ফোল্ডারে থাকে
- **Obsidian-এর উপযোগী**: টাইপ করা প্রপার্টি, তৈরি **Bases** ভিউ (মিটিং, সিদ্ধান্ত, আইডিয়া, ক্লায়েন্ট অনুযায়ী), টেমপ্লেট এবং **Tasks/Dataview** ফরম্যাটে কাজ
- **AI কাজ করে, আপনি নিশ্চিত করেন**: আপনার অনুমতি ছাড়া কিছুই সরানো বা মোছা হয় না
- **সক্রিয়**: না জিজ্ঞেস করলেও দেরি হওয়া কাজ আর যোগাযোগহীন ক্লায়েন্টের কথা জানায়
- **বহুভাষিক**: আপনি যে ভাষায় লেখেন, সেই ভাষায় কাজ করে

---

## যেগুলোর সঙ্গে কাজ করে

| প্ল্যাটফর্ম | কীভাবে কাজ করে | ইনস্টল |
|------|------|------|
| **Claude desktop** | প্লাগইন (13টি স্কিল + 68টি সাব-এজেন্ট) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | মার্কেটপ্লেস থেকে প্লাগইন (স্কিল + সাব-এজেন্ট) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | মার্কেটপ্লেস থেকে প্লাগইন (স্কিল) + 68টি নেটিভ Codex এজেন্ট | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

vault সেট করা হয় একটি **`AGENTS.md`** ফাইল দিয়ে, যা বেশিরভাগ এজেন্টের পড়া উন্মুক্ত মান; সঙ্গে থাকে এক লাইনের একটি `CLAUDE.md`, যা সেটি ইমপোর্ট করে যাতে Claude-ও একই নির্দেশনা লোড করে।

---

## কাজ করতে দেখুন

আপনি একটি ট্রান্সক্রিপ্ট পেস্ট করেন (বা শুধু বলেন *"ACME-র সঙ্গে Q1 লঞ্চ নিয়ে আমার মিটিং হয়েছে: বাজেট অনুমোদিত, Ana শুক্রবারের মধ্যে সংশোধিত পরিকল্পনা পাঠাবে"*)। Alembra তিনটি জিনিস লেখে:

**1. মিটিং নোট** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. কাজের তালিকা** — `Tasks ACME.md`-এ যোগ হয় `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, সেই ফরম্যাটে যা Obsidian-এর **Tasks** প্লাগইন বোঝে।

**3. ক্লায়েন্ট ড্যাশবোর্ড** — `ACME.md`-এ লেখা হয় *শেষ মিটিং: [[2026-12-17 Q1 launch kickoff]]*, আর এর ভেতরের **Bases** টেবিল ACME-র সব মিটিং ও সিদ্ধান্ত দেখায়।

পরদিন সকালে *"brief"* সূচি, দেরি হওয়া কাজ এবং Ana-র পরিকল্পনা যে শুক্রবার আসার কথা, তা দেখায়।

---

## ৫ মিনিটে শুরু

### 1. টুলগুলো ইনস্টল করুন

| টুল | কাজ | Link |
|------|------|------|
| **একটি AI এজেন্ট (আবশ্যক)** | প্লাগইন চালায়; যেকোনো একটি বেছে নিন | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | আপনার নোট দেখার ভিজ্যুয়াল ব্রাউজার (জোরালোভাবে সুপারিশকৃত) | [obsidian.md](https://obsidian.md) |
| **সিঙ্ক (ঐচ্ছিক)** | ব্যাকআপ এবং যেকোনো জায়গা থেকে অ্যাক্সেস: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive বা Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. vault কোথায় থাকবে তা ঠিক করুন

আপনার কম্পিউটারে একটি ফোল্ডার বেছে নিন। সব নোট, মিটিং আর সিদ্ধান্ত এখানেই সংরক্ষিত হবে।

- **সবচেয়ে সহজ**: `~/Documents/Alembra`-এর মতো একটি ফোল্ডার তৈরি করুন
- **স্বয়ংক্রিয় ক্লাউড ব্যাকআপসহ**: এটি একটি সিঙ্ক ফোল্ডারের ভেতরে তৈরি করুন (`~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` বা iCloud Drive)
- **অভিজ্ঞ ব্যবহারকারী**: ব্যক্তিগত GitHub রিপোজিটরিতে vault-এর সংস্করণ রাখতে [Obsidian Git](https://github.com/Vinzent03/obsidian-git) ব্যবহার করুন

### 3. Alembra প্লাগইন ইনস্টল করুন

<a id="claude-desktop-app"></a>
#### Claude ডেস্কটপ অ্যাপ

**প্রস্তাবিত — Claude-এর অফিসিয়াল প্লাগইন ডিরেক্টরি থেকে:** **[Claude প্লাগইন ডিরেক্টরিতে Alembra](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** খুলে **Install** চাপুন। আপডেট নিজে থেকেই আসে।

**বিকল্প ১: ফাইল থেকে**

1. ফাইলটি ডাউনলোড করুন [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Claude খুলুন → **Settings** → **Plugins**
3. `.plugin` ফাইলটি প্যানেলে টেনে আনুন (বা **Install from file**-এ ক্লিক করুন)

**বিকল্প ২: মার্কেটপ্লেস থেকে (আপডেট পাবেন):** Claude → **Settings** → **Plugins**-এ এই URL দিয়ে একটি মার্কেটপ্লেস যোগ করুন `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Claude Code (v2.1.275+)-এর ভেতরে, এক ধাপে:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

অথবা টার্মিনাল থেকে:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Claude Code আবার চালু করুন (`/quit` করে আবার খুলুন)।

<a id="codex"></a>
#### Codex (CLI)

টার্মিনালে পেস্ট করুন:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

অথবা মার্কেটপ্লেস যোগ করার পর Codex-এর ভেতরে `/plugins` দিয়ে ইনস্টল করুন।

**Codex ডেস্কটপ অ্যাপ (ChatGPT / Codex):** অ্যাপ আর কমান্ড লাইন একই প্লাগইন কনফিগারেশন (`~/.codex`) ব্যবহার করে। ওপরের দুটি কমান্ড একবার টার্মিনালে চালান, অ্যাপ আবার চালু করুন, তাহলে Alembra **Plugins**-এ দেখা যাবে। স্কিলগুলো সাধারণ ভাষায় বা `@alembra` উল্লেখ করে ব্যবহার করুন।

<a id="codex-agents"></a>
##### Codex-এ 68 জন বিশেষজ্ঞ এজেন্ট ইনস্টল করুন (সুপারিশকৃত)

Codex প্লাগইন স্কিল ইনস্টল করে, কিন্তু এজেন্ট নয়; তাই Alembra তার এজেন্টগুলো Codex-এর নেটিভ ফরম্যাটে [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents)-এ দেয়। একটি উপায় বেছে নিন:

- **স্বয়ংক্রিয়ভাবে:** আপনার vault-এ Codex-কে বলুন **"আমার সেকেন্ড ব্রেইন সেট আপ করো"** এবং এজেন্ট ইনস্টল করার প্রস্তাবে রাজি হন। সেটআপ সেগুলো vault-এর `.codex/agents/`-এ কপি করে দেয়।
- **হাতে, শুধু এই vault-এর জন্য** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **হাতে, সব প্রজেক্টের জন্য:** একই ফাইলগুলো `~/.codex/agents/`-এ কপি করুন।
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

প্লাগইন ক্যাশ নেই? `git clone https://github.com/felipe-venturini/alembra.git` চালান এবং `alembra/integrations/codex/agents/` থেকে কপি করুন। Codex আবার চালু করে জিজ্ঞেস করুন *"তুমি Alembra-এর কোন কোন এজেন্ট ব্যবহার করতে পারো?"*: `vault-researcher`-এর মতো নাম দেখতে পাওয়া উচিত। এই ফাইলগুলো ছাড়াও Alembra Codex-এ সাধারণ সাব-এজেন্ট দিয়ে কাজ করে।

<a id="other-agents"></a>
#### Gemini CLI

Alembra একটি [Gemini CLI এক্সটেনশন](https://geminicli.com/docs/extensions/) (এটি [এক্সটেনশন গ্যালারিতেও](https://geminicli.com/extensions/) আছে)। টার্মিনালে (Gemini সেশনের বাইরে):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

নিশ্চিত করুন, তারপর আপনার vault ফোল্ডার থেকে Gemini CLI চালু করুন (`cd ~/Documents/Alembra && gemini`)। `/extensions list` দিয়ে দেখুন (**alembra** 13টি skill সহ দেখা যাবে) এবং বলুন **"set up my second brain"**।

- **আপডেট:** `gemini extensions update alembra` (অথবা `--auto-update` দিয়ে ইনস্টল করুন)।
- **যা পাবেন:** 13টি skill, একটি কনটেক্সট ফাইল যা Gemini-কে vault-এর `AGENTS.md` পড়তে বলে, এবং 68 জন বিশেষজ্ঞ শুধু-পড়ার সাব-এজেন্ট হিসেবে।
- **Vault নির্দেশনা:** Gemini CLI ডিফল্টভাবে `GEMINI.md` পড়ে, `AGENTS.md` নয়। সেটআপ এক লাইনের `GEMINI.md` (`@AGENTS.md`) তৈরি করার প্রস্তাব দেয়।
- **আনইনস্টল:** `gemini extensions uninstall alembra`। আপনার নোট অপরিবর্তিত থাকে।

#### Cursor, Copilot, Gemini CLI এবং অন্যান্য এজেন্ট

যেকোনো [Agent Skills](https://agentskills.io)-সামঞ্জস্যপূর্ণ এজেন্ট সরাসরি Alembra-এর স্কিল ব্যবহার করে:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

স্কিল ফোল্ডার কোথায়, তা আপনার এজেন্টের ডকুমেন্টেশনে দেখুন।

### 4. vault ফোল্ডারে আপনার এজেন্ট খুলুন

- **ডেস্কটপ অ্যাপ (Claude, ChatGPT/Codex):** ধাপ ২-এর ফোল্ডারটি প্রজেক্ট ফোল্ডার হিসেবে বেছে নিন।
- **কমান্ড লাইন (`claude`, `codex`):** ফোল্ডারে যান (`cd ~/Documents/Alembra`) এবং সেখান থেকে `claude` বা `codex` চালান।

### 5. সেটআপ চালান

আপনার এজেন্টকে বলুন:

> **"আমার সেকেন্ড ব্রেইন সেট আপ করো"**

সেটআপ আপনার প্রেক্ষাপট (ক্লায়েন্ট, প্রোডাক্ট, টুল) জানতে চায়, ফোল্ডার তৈরি করে, আপনার জন্য একটি **`AGENTS.md`** (এবং `CLAUDE.md` ব্রিজ) লেখে, Obsidian Bases ভিউ ও টেমপ্লেট তৈরি করে এবং দৈনিক ব্রিফিং ও সাপ্তাহিক রিভিউ শিডিউল করার প্রস্তাব দেয়।

### 6. ব্যবহার শুরু করুন

- প্রতিদিন সকালে বলুন **"brief"** → আজকের সূচি, দেরি হওয়া কাজ আর ফলো-আপ
- প্রতিটি কলের পর বলুন **"X-এর সঙ্গে আমার একটা মিটিং হয়েছে"** → এজেন্ট নোট লেখে আর আপনার কাজ আপডেট করে
- প্রতি শুক্রবার বলুন **"weekly review"** → এজেন্ট সপ্তাহের সারসংক্ষেপ দেয়

---

## প্লাগইনে কী আছে

### 13টি স্কিল

স্কিলগুলো উন্মুক্ত [Agent Skills](https://agentskills.io) ফরম্যাট মেনে চলে এবং ওপরের সব প্ল্যাটফর্মে কাজ করে।

| Skill | কাজ | উদাহরণ |
|------|------|------|
| `setup-alembra` | শূন্য থেকে vault তৈরি করে (বা পুরোনোটি আপডেট করে) | "আমার সেকেন্ড ব্রেইন সেট আপ করো" |
| `user-profile` | আপনার পেশাগত ও ব্যক্তিগত প্রোফাইল সংরক্ষণ করে | "আমার প্রোফাইল আপডেট করো" |
| `new-meeting` | ট্রান্সক্রিপ্ট বা নোটকে কাজসহ মিটিং নোটে পরিণত করে | "X-এর সঙ্গে আমার একটা মিটিং হয়েছে" |
| `meeting-prep` | মিটিংয়ের প্রস্তুতি: আগের নোট, কাজ, বিষয় | "X-এর সঙ্গে মিটিংয়ের প্রস্তুতি নাও" |
| `capture-idea` | দ্রুত আইডিয়া লিখে রাখে, নিজে থেকেই সাজিয়ে | "এটা লিখে রাখো: …" |
| `new-decision` | একটি সিদ্ধান্ত (ADR) লিখে রাখে | "একটা সিদ্ধান্ত লিখে রাখো" |
| `knowledge-search` | vault-এ খোঁজে, সারসংক্ষেপ ও উৎসসহ | "X সম্পর্কে আমি কী জানি?" |
| `stakeholder-update` | ক্লায়েন্ট বা প্রজেক্টের স্ট্যাটাস রিপোর্ট | "X-এর অবস্থা" |
| `daily-brief` | সকালের ব্রিফিং: সূচি, দেরি, ফলো-আপ | "brief" |
| `weekly-review` | শুক্রবারের সারাংশ: শেষ হয়েছে, ঝুঁকিতে, পরবর্তী | "weekly review" |
| `process-inbox` | গন্তব্যহীন ফাইল আপনার নিশ্চিতকরণসহ সাজায় | "ইনবক্স প্রসেস করো" |
| `process-meeting-emails` | Gemini / Fireflies / Otter ইমেইল → মিটিং নোট | "মিটিং ইমেইল প্রসেস করো" |
| `specialist` | প্রশ্ন বিশেষজ্ঞদের কাছে পাঠায়, একজন বিচারক মীমাংসা করে | "/specialist marketing …" |

### 68টি এজেন্ট

এজেন্টগুলো স্বাধীন, শুধু-পড়া উপ-প্রক্রিয়া। Claude Code এগুলোকে নেটিভ সাব-এজেন্ট হিসেবে চালায়; Codex-এ এগুলো নেটিভ এজেন্ট হিসেবে ইনস্টল হয় (ওপরে দেখুন); অন্য প্ল্যাটফর্মে `specialist` ও `knowledge-search` স্কিল এগুলোকে সাধারণ সাব-এজেন্ট হিসেবে বা কথোপকথনের ভেতরেই চালায়।

| এজেন্ট | কাজ | কখন |
|------|------|------|
| `vault-researcher` | কথোপকথন ভারী না করে অনেক ফাইল পড়ে | যখন `knowledge-search` ১৫টির বেশি ফাইল পায় |
| `vault-auditor` | vault-এর স্বাস্থ্য পরীক্ষা | চাইলে বা সাপ্তাহিক |
| `specialist-judge` | বিচারক: বিশেষজ্ঞ বাছাই করে ও তাদের রিপোর্ট মেলায় | `specialist`-এর মাধ্যমে |
| `marketing-*` | BI, মিডিয়া, SEO, সোশ্যাল, পরিকল্পনা, ক্লায়েন্ট সার্ভিস, ক্রিয়েটিভ, প্রোডাকশন, অপারেশনস | `specialist marketing` |
| `tech-*` | ইঞ্জিনিয়ারিং ও ইনফ্রাস্ট্রাকচার | `specialist tech` |
| `finance-*` | কন্ট্রোলারশিপ ও আর্থিক কার্যক্রম | `specialist finance` |
| `hr-*` | মানবসম্পদ: CHRO, বিজনেস পার্টনার, নিয়োগ, প্রশিক্ষণ, সংস্কৃতি | `specialist hr` |
| `dp-*` | কর্মী প্রশাসন: বেতন, সুবিধা | `specialist dp` |
| `legal-*` | আইনি পরামর্শ ও কমপ্লায়েন্স (DPO/LGPD) | `specialist legal` |
| `admin-*` | প্রশাসন ও সুবিধা ব্যবস্থাপনা | `specialist admin` |

### নির্ধারিত কাজ

সেটআপ এগুলো আপনার প্ল্যাটফর্মের শিডিউলার দিয়ে বা একটি তৈরি cron লাইন (`claude -p` / `codex exec`) দিয়ে শিডিউল করার প্রস্তাব দেয়:

| কাজ | কখন | Skill |
|------|------|------|
| Daily brief | সকাল ৮টা, কর্মদিবস | `daily-brief` |
| Weekly review | বিকেল ৫টা, শুক্রবার | `weekly-review` |
| মিটিং ইমেইল | প্রতি ২ ঘণ্টায় | `process-meeting-emails` |
| vault অডিট | সকাল ৯টা, সোমবার | `vault-auditor` |

---

## আপনার vault কীভাবে সাজানো

Alembra এই কাঠামো তৈরি করে ও বজায় রাখে; আপনার এজেন্ট জানে কোন জিনিস কোথায় যাবে।

```
AGENTS.md               ← vault-এর নির্দেশনা, যেকোনো এজেন্ট পড়ে
CLAUDE.md               ← Claude-এর জন্য এক লাইনের ব্রিজ (@AGENTS.md)
clients/{client}/       ← প্রতিটি ক্লায়েন্টের একটি ফোল্ডার
  {Client}.md           ← ড্যাশবোর্ড: যোগাযোগ, প্রজেক্ট, অবস্থা (+ Bases ভিউ)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← সহায়ক নথি
  Tasks {Client}.md     ← খোলা কাজ
products/               ← আপনার প্রোডাক্ট (যদি থাকে)
operational/            ← অভ্যন্তরীণ কাজ, সেটআপ
personal/               ← ব্যক্তিগত প্রজেক্ট ও লক্ষ্য
shared/                 ← টেমপ্লেট, Bases ভিউ (.base), সংযুক্তি
inbox/                  ← গন্তব্যহীন জিনিস
archive/                ← শেষ হওয়া জিনিস: এখানে সরানো হয়, কখনো মোছা হয় না
```

> 💡 **Obsidian-এ:** সব মিটিং টেবিল আকারে দেখতে `shared/bases/Meetings.base` খুলুন। কাজের `📅` তারিখগুলো ফিল্টার ও রিমাইন্ডার হিসেবে কাজ করাতে কমিউনিটি প্লাগইন **Tasks** ইনস্টল করুন।

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Mind++ (1.x) থেকে Alembra 2.0-এ আপগ্রেড

v2.0.0-এ Mind++-এর নাম বদলে **Alembra** রাখা হয়েছে। এটি একই প্লাগইন: একই স্কিল, একই এজেন্ট, একই vault ফরম্যাট। **আপনার নোটে কোনো পরিবর্তন লাগবে না।** `Mind++` নামের ফোল্ডার, `# Mind++ — vault instructions` শিরোনাম বা `mind-plus-plus-*` নামের নির্ধারিত কাজ আগের মতোই চলবে।

- **Claude Code ও Claude অ্যাপ (মার্কেটপ্লেস থেকে):** মার্কেটপ্লেস জানায় যে `mind-plus-plus` এখন `alembra`, আর পরের আপডেটে ইনস্টলেশন ও সেটিংস নিজে থেকেই স্থানান্তরিত হয়। এখনই করতে: `claude plugin marketplace update felipe-venturini`, তারপর `/reload-plugins` বা রিস্টার্ট।
- **Claude অ্যাপ (`.plugin` ফাইল থেকে):** [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) ইনস্টল করুন, তারপর Mind++ সরিয়ে দিন যাতে স্কিল দুবার না দেখায়।
- **Codex:** `mind-plus-plus@felipe-venturini` 1.3.0-এই থাকবে, কারণ Codex নাম-পরিবর্তন অনুসরণ করে না: এটি কাজ করবে, তবে আর আপডেট পাবে না। 2.0 ও পরের সংস্করণ পেতে: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`।
- **অন্যান্য এজেন্ট (git clone):** রিপোজিটরি এখন `felipe-venturini/alembra`, আর GitHub পুরোনো ঠিকানা রিডাইরেক্ট করে। `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- নেমস্পেসসহ কমান্ড বদলায়: `/mind-plus-plus:daily-brief`-এর বদলে `/alembra:daily-brief`। সাধারণ ভাষার অনুরোধ আগের মতোই কাজ করে। সেটআপ স্কিল এখন `setup-alembra`; `setup-mind-plus-plus` 2.x-এ বিকল্প নাম হিসেবে থাকবে।
- `Plugin "mind-plus-plus" not found in marketplace` দেখছেন? আপনার Claude Code নাম-পরিবর্তন সাপোর্টের চেয়ে পুরোনো: আপডেট করুন, অথবা `claude plugin uninstall mind-plus-plus@felipe-venturini` ও `claude plugin install alembra@felipe-venturini` চালান।

---

## 1.2.x থেকে আপগ্রেড (CLAUDE.md → AGENTS.md)

**কিছুই ভাঙবে না।** v1.3.0-এর আগে তৈরি vault তাদের নির্দেশনা `CLAUDE.md`-তে রাখে, এবং সব স্কিল সেটি পড়তে থাকে। Codex ও অন্যান্য এজেন্টও যাতে আপনার vault ব্যবহার করতে পারে, তার জন্য প্লাগইন আপডেট করুন এবং আবার বলুন **"আমার সেকেন্ড ব্রেইন সেট আপ করো"**। সেটআপ *প্রস্তাব দেয়* (কখনো জোর করে না) আপনার `CLAUDE.md` একটি নতুন `AGENTS.md`-তে কপি করার, `CLAUDE.md`-কে `@AGENTS.md` ব্রিজ হিসেবে রাখার এবং `archive/CLAUDE.pre-1.3.0.md`-এ একটি ব্যাকআপ রাখার।

---

## গোপনীয়তা

সবকিছু আপনার কম্পিউটারে থাকে। Alembra আপনার ডেটা কোথাও পাঠায় না। শুধু আপনার বেছে নেওয়া মডেল প্রোভাইডার এবং আপনার চালু করা কানেক্টর (যেমন Gmail বা Google Calendar) জড়িত থাকে, আর সেগুলো ঐচ্ছিক। আপনার প্রোফাইল vault-এর লুকানো ফোল্ডার `.auto-memory/`-এ থাকে।

---

## প্রায়শ জিজ্ঞাসিত প্রশ্ন

**এটি কি Codex/ChatGPT-এ চলে, নাকি শুধু Claude-এ?** দুটোতেই, এবং Cursor, Copilot, Gemini CLI ও অন্যান্য `AGENTS.md`-সামঞ্জস্যপূর্ণ এজেন্টেও।

**এটি কি বিনামূল্যে?** হ্যাঁ, MIT লাইসেন্স। আপনি শুধু যে AI এজেন্ট আগে থেকে ব্যবহার করছেন তার জন্য টাকা দেন।

**Markdown জানা কি দরকার?** না। এজেন্ট আপনার হয়ে লেখে।

**Obsidian ছাড়া কি চলবে?** হ্যাঁ, শুধু ফোল্ডারটাই লাগে, তবে Obsidian জোরালোভাবে সুপারিশকৃত।

**এটি কি বাংলায় কাজ করে?** হ্যাঁ। সেটআপে আপনার ভাষা জানান, এজেন্ট সেই ভাষায় লিখবে। বহনযোগ্যতার জন্য ফোল্ডারের নাম ইংরেজিতে থাকে।

**আমি আগে থেকেই Claude-এ Alembra ব্যবহার করি। আপডেটে কি আমার vault ভেঙে যাবে?** না। দেখুন [1.2.x থেকে আপগ্রেড](#upgrading)।

আরও প্রশ্ন [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ)-তে।

---

## কৃতজ্ঞতা

**সহ-লেখক:** [Felipe Venturini](https://github.com/felipe-venturini) ও [sioux1to1](https://github.com/sioux1to1)। [Obsidian](https://obsidian.md) কমিউনিটি থেকে অনুপ্রাণিত এবং উন্মুক্ত মানের ওপর তৈরি: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) ও [Agent Plugins](https://agent-plugins.org)।

---

## রোডম্যাপ

- ডেমো ভিডিও এবং Obsidian-এ vault-এর স্ক্রিনশট
- BI বিশেষজ্ঞদের জন্য লাইভ ডেটা (`~~analytics` কানেক্টর)
- আরও বিশেষজ্ঞ ক্ষেত্র ও অনুবাদ: [একটি প্রস্তাব করুন](https://github.com/felipe-venturini/alembra/issues/new/choose)

কী রিলিজ হয়েছে তা দেখতে [খোলা issue](https://github.com/felipe-venturini/alembra/issues) ও [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) দেখুন।

---

## অবদান রাখুন

Alembra ওপেন সোর্স (MIT)। বাগ ও আইডিয়া → [issue খুলুন](https://github.com/felipe-venturini/alembra/issues)। কোড → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md)। Alembra কাজে লাগলে GitHub-এ একটি ⭐ অন্যদের এটি খুঁজে পেতে সাহায্য করে।

🙌 **প্রথমবার অবদান রাখছেন?** [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) বা [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) লেবেলযুক্ত একটি issue বেছে নিন। অনুবাদ বা নতুন বিশেষজ্ঞ যোগ করা চমৎকার প্রথম pull request, আর কোনোটিতেই কোড লিখতে হয় না।

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## লাইসেন্স

MIT: ব্যবহার, পরিবর্তন, বিতরণ ও বাণিজ্যিক ব্যবহারের জন্য মুক্ত। দেখুন [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)।
