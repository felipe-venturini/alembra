<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — Obsidian کے لیے AI سیکنڈ برین (Claude Code، Codex اور کوئی بھی AGENTS.md ایجنٹ)

**اپنے AI ایجنٹ کو ایک فعال سیکنڈ برین بنائیں: میٹنگ نوٹس، کام، روزانہ بریفنگ اور فیصلے، سب آپ کے اپنے Obsidian vault میں سادہ Markdown کی صورت میں محفوظ۔**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 ان زبانوں میں دستیاب: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **دستاویزات اور رہنما** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **ویب سائٹ** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ کا نام اب Alembra ہے۔** وہی پلگ اِن، نیا نام (v2.0.0)۔ پہلے سے Mind++ استعمال کر رہے ہیں؟ آپ کے vault میں کوئی تبدیلی نہیں چاہیے اور انسٹالیشن خود منتقل ہو جاتی ہے؛ دیکھیں [Mind++ سے اپ گریڈ](#alembra-2)۔

**Alembra ایک مفت اور اوپن سورس پلگ اِن ہے جو Obsidian کو AI سیکنڈ برین بنا دیتا ہے۔** یہ [Claude](https://claude.ai/download) (ڈیسک ٹاپ ایپ اور Claude Code)، [OpenAI Codex](https://developers.openai.com/codex) اور ہر اس ایجنٹ کے ساتھ کام کرتا ہے جو [`AGENTS.md`](https://agents.md) اور [Agent Skills](https://agentskills.io) پڑھتا ہے: Cursor، GitHub Copilot، Gemini CLI اور دیگر۔ یہ میٹنگز کو منظم نوٹس میں بدلتا ہے، ہر کلائنٹ اور پروجیکٹ کے لیے آپ کے وعدوں پر نظر رکھتا ہے، ہر صبح بریفنگ اور ہر ہفتے جائزہ دیتا ہے، فیصلوں کو ADR کی صورت میں درج کرتا ہے اور کاروباری سوالات 68 صرف پڑھنے والے ماہرین تک پہنچاتا ہے۔ سب کچھ آپ کے اپنے [Obsidian](https://obsidian.md) vault میں Markdown کی صورت میں رہتا ہے: کوئی ڈیٹا بیس نہیں، کسی کمپنی پر انحصار نہیں، اور پلگ اِن آپ کا ڈیٹا کہیں نہیں بھیجتا۔

**ڈاؤن لوڈ کریں → [تازہ ترین ریلیز](https://github.com/felipe-venturini/alembra/releases/latest)** · **یہاں انسٹال کریں → [Claude پلگ اِن ڈائریکٹری](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [دیگر ایجنٹ](#other-agents)**

| **+2,800** | **+100** | **0** | **+600,000** |
|:---:|:---:|:---:|:---:|
| انسٹالز | ادارے | ان انسٹال اب تک | لوڈز، صفر غلطیاں |

<sub>Claude پلگ اِن اینالیٹکس، 20 ستمبر تا 16 دسمبر 2026۔</sub>

---

## پہلی بار استعمال کر رہے ہیں؟ یہاں سے شروع کریں۔

**Obsidian** ایک مفت ایپ ہے ([obsidian.md](https://obsidian.md)) جو آپ کے کمپیوٹر پر `.md` (Markdown) ٹیکسٹ فائلوں والا فولڈر پڑھ کر اسے خوبصورت، باہم جڑی نوٹ بک کی طرح دکھاتی ہے۔ چونکہ سب کچھ سادہ ٹیکسٹ ہے، **آپ کے نوٹس ہمیشہ آپ کے رہتے ہیں**: نہ سبسکرپشن، نہ کوئی کمپنی جو بند ہو جائے۔

**AI ایجنٹ** (Claude: [claude.ai/download](https://claude.ai/download) یا کمانڈ لائن `claude`؛ Codex: ChatGPT ڈیسک ٹاپ ایپ یا کمانڈ لائن `codex`؛ یا کوئی اور) آپ کے کمپیوٹر پر فائلیں پڑھ اور لکھ سکتا ہے۔ Alembra انسٹال کرنے کے بعد ایجنٹ اس فولڈر میں نوٹس ترتیب دینے کا ایک طے شدہ طریقہ سیکھ لیتا ہے: جب آپ کہتے ہیں "میری علی کے ساتھ میٹنگ ہوئی"، تو وہ میٹنگ نوٹ لکھتا ہے، کام الگ کرتا ہے اور آپ کی کاموں کی فہرست اپ ڈیٹ کرتا ہے۔

**آپ کو ڈویلپر ہونے کی ضرورت نہیں۔** Git یا YAML جاننے کی ضرورت نہیں۔ ڈھانچہ Alembra سنبھالتا ہے؛ آپ بس اپنے ایجنٹ سے بات کرتے ہیں۔

> 💡 **"ٹرمینل" کیا ہے؟** وہ ایپ جس میں کمانڈز ٹائپ کی جاتی ہیں: macOS پر **Terminal**، Windows پر **PowerShell**۔ نیچے کوئی کوڈ بلاک نظر آئے تو اسے کاپی کریں، ٹرمینل میں پیسٹ کریں اور Enter دبائیں۔ اگر آپ صرف ڈیسک ٹاپ ایپس (Claude یا ChatGPT) استعمال کرتے ہیں تو اس کی ضرورت بہت کم پڑے گی۔

---

## Alembra کیوں؟

- **کسی کمپنی پر انحصار نہیں**: آپ کا ڈیٹا `.md` فائلیں ہیں جو کسی بھی ایڈیٹر میں کھلتی ہیں
- **کسی ماڈل پر انحصار نہیں**: ایک ہی vault Claude، Codex اور ہر `AGENTS.md` سے مطابقت رکھنے والے ایجنٹ کے ساتھ چلتا ہے
- **بطورِ طے شدہ نجی**: سب کچھ آپ کے کمپیوٹر پر، آپ کے فولڈر میں رہتا ہے
- **Obsidian کے مطابق**: ٹائپ شدہ پراپرٹیز، تیار **Bases** ویوز (میٹنگز، فیصلے، آئیڈیاز، ہر کلائنٹ کے لیے)، ٹیمپلیٹس اور **Tasks/Dataview** فارمیٹ میں کام
- **AI کام کرتا ہے، آپ تصدیق کرتے ہیں**: آپ کی اجازت کے بغیر کچھ بھی منتقل یا حذف نہیں ہوتا
- **فعال**: بغیر پوچھے بتاتا ہے کہ کون سے کام تاخیر میں ہیں اور کن کلائنٹس سے رابطہ نہیں ہوا
- **کثیر لسانی**: آپ جس زبان میں لکھیں، اسی میں کام کرتا ہے

---

## ان کے ساتھ کام کرتا ہے

| پلیٹ فارم | کیسے کام کرتا ہے | انسٹالیشن |
|------|------|------|
| **Claude desktop** | پلگ اِن (13 اسکلز + 68 سب ایجنٹس) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | مارکیٹ پلیس سے پلگ اِن (اسکلز + سب ایجنٹس) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | مارکیٹ پلیس سے پلگ اِن (اسکلز) + 68 نیٹو Codex ایجنٹس | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

vault کو ایک **`AGENTS.md`** فائل سے ترتیب دیا جاتا ہے، جو زیادہ تر ایجنٹس کا پڑھا جانے والا کھلا معیار ہے، اور ساتھ ایک سطر کی `CLAUDE.md` ہوتی ہے جو اسے امپورٹ کرتی ہے تاکہ Claude بھی وہی ہدایات لوڈ کرے۔

---

## اسے کام کرتے دیکھیں

آپ ایک ٹرانسکرپٹ پیسٹ کرتے ہیں (یا بس کہتے ہیں *"میری ACME کے ساتھ Q1 لانچ پر میٹنگ ہوئی: بجٹ منظور ہو گیا، Ana جمعہ تک نظرثانی شدہ پلان بھیجے گی"*)۔ Alembra تین چیزیں لکھتا ہے:

**1. میٹنگ نوٹ** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. کاموں کی فہرست** — `Tasks ACME.md` میں `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19` شامل ہوتا ہے، اس فارمیٹ میں جسے Obsidian کا **Tasks** پلگ اِن سمجھتا ہے۔

**3. کلائنٹ ڈیش بورڈ** — `ACME.md` میں *آخری میٹنگ: [[2026-12-17 Q1 launch kickoff]]* لکھا جاتا ہے، اور اس میں شامل **Bases** جدول ACME کی تمام میٹنگز اور فیصلے دکھاتا ہے۔

اگلی صبح *"brief"* شیڈول، تاخیر والے کام، اور یہ دکھاتا ہے کہ Ana کا پلان جمعہ کو آنا ہے۔

---

## 5 منٹ میں آغاز

### 1. ٹولز انسٹال کریں

| ٹول | کام | Link |
|------|------|------|
| **AI ایجنٹ (ضروری)** | پلگ اِن چلاتا ہے؛ کوئی ایک منتخب کریں | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | آپ کے نوٹس کا بصری براؤزر (پرزور سفارش) | [obsidian.md](https://obsidian.md) |
| **سنک (اختیاری)** | بیک اپ اور ہر جگہ سے رسائی: [Obsidian Git](https://github.com/Vinzent03/obsidian-git)، Google Drive، iCloud، OneDrive یا Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. طے کریں کہ vault کہاں ہوگا

اپنے کمپیوٹر پر ایک فولڈر منتخب کریں۔ آپ کے تمام نوٹس، میٹنگز اور فیصلے یہیں محفوظ ہوں گے۔

- **سب سے آسان**: `~/Documents/Alembra` جیسا فولڈر بنائیں
- **خودکار کلاؤڈ بیک اپ کے ساتھ**: اسے کسی سنک فولڈر میں بنائیں (`~/Google Drive/Alembra`، `~/OneDrive/Alembra`، `~/Dropbox/Alembra` یا iCloud Drive)
- **ماہر صارف**: vault کو نجی GitHub ریپوزٹری میں ورژن کرنے کے لیے [Obsidian Git](https://github.com/Vinzent03/obsidian-git) استعمال کریں

### 3. Alembra پلگ اِن انسٹال کریں

<a id="claude-desktop-app"></a>
#### Claude ڈیسک ٹاپ ایپ

**تجویز کردہ — Claude کی آفیشل پلگ اِن ڈائریکٹری سے:** **[Claude پلگ اِن ڈائریکٹری میں Alembra](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** کھولیں اور **Install** پر کلک کریں۔ اپ ڈیٹس خود بخود آتی ہیں۔

**آپشن 1: فائل سے**

1. فائل ڈاؤن لوڈ کریں [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Claude کھولیں ← **Settings** ← **Plugins**
3. `.plugin` فائل کو پینل میں گھسیٹ کر چھوڑیں (یا **Install from file** پر کلک کریں)

**آپشن 2: مارکیٹ پلیس سے (اپ ڈیٹس ملتی رہیں گی):** Claude ← **Settings** ← **Plugins** میں اس URL سے ایک مارکیٹ پلیس شامل کریں `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Claude Code (v2.1.275+) کے اندر، ایک ہی قدم میں:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

یا ٹرمینل سے:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Claude Code دوبارہ شروع کریں (`/quit` کر کے پھر کھولیں)۔

<a id="codex"></a>
#### Codex (CLI)

ٹرمینل میں پیسٹ کریں:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

یا مارکیٹ پلیس شامل کرنے کے بعد Codex کے اندر `/plugins` سے انسٹال کریں۔

**Codex ڈیسک ٹاپ ایپ (ChatGPT / Codex):** ایپ اور کمانڈ لائن ایک ہی پلگ اِن کنفیگریشن (`~/.codex`) استعمال کرتے ہیں۔ اوپر کی دونوں کمانڈز ایک بار ٹرمینل میں چلائیں، ایپ دوبارہ شروع کریں، اور Alembra **Plugins** میں نظر آئے گا۔ اسکلز عام زبان میں یا `@alembra` کے ذکر کے ساتھ استعمال کریں۔

<a id="codex-agents"></a>
##### Codex میں 68 ماہر ایجنٹس انسٹال کریں (تجویز کردہ)

Codex پلگ اِنز اسکلز انسٹال کرتے ہیں مگر ایجنٹس نہیں، اس لیے Alembra اپنے ایجنٹس Codex کے نیٹو فارمیٹ میں [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents) میں فراہم کرتا ہے۔ کوئی ایک طریقہ منتخب کریں:

- **خودکار:** اپنے vault میں Codex سے کہیں **"میرا سیکنڈ برین سیٹ اپ کرو"** اور ایجنٹس انسٹال کرنے کی پیشکش قبول کریں۔ سیٹ اپ انہیں vault کے `.codex/agents/` میں کاپی کر دیتا ہے۔
- **دستی، صرف اس vault کے لیے** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **دستی، تمام پروجیکٹس کے لیے:** یہی فائلیں `~/.codex/agents/` میں کاپی کریں۔
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

پلگ اِن کیش موجود نہیں؟ `git clone https://github.com/felipe-venturini/alembra.git` چلائیں اور `alembra/integrations/codex/agents/` سے کاپی کریں۔ Codex دوبارہ شروع کریں اور پوچھیں *"تم Alembra کے کون سے ایجنٹس استعمال کر سکتے ہو؟"*: آپ کو `vault-researcher` جیسے نام نظر آنے چاہییں۔ ان فائلوں کے بغیر بھی Alembra Codex میں عام سب ایجنٹس کے ساتھ کام کرتا ہے۔

<a id="other-agents"></a>
#### Gemini CLI

Alembra ایک [Gemini CLI ایکسٹینشن](https://geminicli.com/docs/extensions/) ہے (یہ [ایکسٹینشن گیلری](https://geminicli.com/extensions/) میں بھی ہے)۔ ٹرمینل میں (Gemini سیشن سے باہر):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

تصدیق کریں، پھر اپنے vault فولڈر سے Gemini CLI شروع کریں (`cd ~/Documents/Alembra && gemini`)۔ `/extensions list` سے چیک کریں (**alembra** 13 skills کے ساتھ نظر آنا چاہیے) اور کہیں **"set up my second brain"**۔

- **اپ ڈیٹ:** `gemini extensions update alembra` (یا `--auto-update` کے ساتھ انسٹال کریں)۔
- **کیا ملتا ہے:** 13 skills، ایک کانٹیکسٹ فائل جو Gemini کو vault کی `AGENTS.md` پڑھنے کو کہتی ہے، اور 68 ماہرین صرف-پڑھنے والے سب ایجنٹس کے طور پر۔
- **Vault ہدایات:** Gemini CLI بطورِ ڈیفالٹ `GEMINI.md` پڑھتا ہے، `AGENTS.md` نہیں۔ سیٹ اپ ایک لائن کی `GEMINI.md` (`@AGENTS.md`) بنانے کی پیشکش کرتا ہے۔
- **ان انسٹال:** `gemini extensions uninstall alembra`۔ آپ کے نوٹس کو نہیں چھیڑا جاتا۔

#### Cursor، Copilot، Gemini CLI اور دیگر ایجنٹس

کوئی بھی [Agent Skills](https://agentskills.io) سے مطابقت رکھنے والا ایجنٹ Alembra کی اسکلز براہِ راست استعمال کرتا ہے:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

اسکلز کا فولڈر کہاں ہے، یہ اپنے ایجنٹ کی دستاویزات میں دیکھیں۔

### 4. اپنا ایجنٹ vault فولڈر میں کھولیں

- **ڈیسک ٹاپ ایپس (Claude، ChatGPT/Codex):** قدم 2 والا فولڈر پروجیکٹ فولڈر کے طور پر منتخب کریں۔
- **کمانڈ لائن (`claude`، `codex`):** فولڈر میں جائیں (`cd ~/Documents/Alembra`) اور وہیں سے `claude` یا `codex` چلائیں۔

### 5. سیٹ اپ چلائیں

اپنے ایجنٹ سے کہیں:

> **"میرا سیکنڈ برین سیٹ اپ کرو"**

سیٹ اپ آپ کے سیاق (کلائنٹس، پروڈکٹس، ٹولز) کے بارے میں پوچھتا ہے، فولڈرز بناتا ہے، آپ کے لیے ایک **`AGENTS.md`** (اور `CLAUDE.md` برج) لکھتا ہے، Obsidian Bases ویوز اور ٹیمپلیٹس بناتا ہے، اور روزانہ بریفنگ اور ہفتہ وار جائزہ شیڈول کرنے کی پیشکش کرتا ہے۔

### 6. استعمال شروع کریں

- ہر صبح **"brief"** کہیں ← آج کا شیڈول، تاخیر والے کام اور فالو اپ
- ہر کال کے بعد **"میری X کے ساتھ میٹنگ ہوئی"** کہیں ← ایجنٹ نوٹ لکھتا ہے اور آپ کے کام اپ ڈیٹ کرتا ہے
- ہر جمعہ **"weekly review"** کہیں ← ایجنٹ ہفتے کا خلاصہ دیتا ہے

---

## پلگ اِن میں کیا ہے

### 13 اسکلز

اسکلز کھلے [Agent Skills](https://agentskills.io) فارمیٹ پر ہیں اور اوپر کے تمام پلیٹ فارمز پر چلتی ہیں۔

| Skill | کام | مثال |
|------|------|------|
| `setup-alembra` | شروع سے vault بناتا ہے (یا موجودہ کو اپ ڈیٹ کرتا ہے) | "میرا سیکنڈ برین سیٹ اپ کرو" |
| `user-profile` | آپ کی پیشہ ورانہ اور ذاتی پروفائل محفوظ کرتا ہے | "میری پروفائل اپ ڈیٹ کرو" |
| `new-meeting` | ٹرانسکرپٹ یا نوٹس کو کاموں سمیت میٹنگ نوٹ میں بدلتا ہے | "میری X کے ساتھ میٹنگ ہوئی" |
| `meeting-prep` | میٹنگ کی تیاری: پچھلے نوٹس، کام، موضوعات | "X کے ساتھ میٹنگ کی تیاری کرو" |
| `capture-idea` | آئیڈیاز فوراً درج کرتا ہے، خود ترتیب دے کر | "یہ لکھ لو: …" |
| `new-decision` | فیصلہ (ADR) درج کرتا ہے | "ایک فیصلہ درج کرو" |
| `knowledge-search` | vault میں تلاش، خلاصے اور ماخذ کے ساتھ | "مجھے X کے بارے میں کیا معلوم ہے؟" |
| `stakeholder-update` | کلائنٹ یا پروجیکٹ کی اسٹیٹس رپورٹ | "X کی صورتحال" |
| `daily-brief` | صبح کی بریفنگ: شیڈول، تاخیر، فالو اپ | "brief" |
| `weekly-review` | جمعہ کا خلاصہ: مکمل، خطرے میں، آگے | "weekly review" |
| `process-inbox` | بے ٹھکانہ فائلیں آپ کی تصدیق سے ترتیب دیتا ہے | "انباکس پروسیس کرو" |
| `process-meeting-emails` | Gemini / Fireflies / Otter ای میلز ← میٹنگ نوٹس | "میٹنگ ای میلز پروسیس کرو" |
| `specialist` | سوال ماہرین کو بھیجتا ہے، ایک جج فیصلہ کرتا ہے | "/specialist marketing …" |

### 68 ایجنٹس

ایجنٹس خود مختار، صرف پڑھنے والے ذیلی عمل ہیں۔ Claude Code انہیں نیٹو سب ایجنٹس کے طور پر چلاتا ہے؛ Codex میں یہ نیٹو ایجنٹس کے طور پر انسٹال ہوتے ہیں (اوپر دیکھیں)؛ دیگر پلیٹ فارمز پر `specialist` اور `knowledge-search` اسکلز انہیں عام سب ایجنٹس کے طور پر یا گفتگو کے اندر ہی چلاتی ہیں۔

| ایجنٹ | کام | کب |
|------|------|------|
| `vault-researcher` | گفتگو کو بوجھل کیے بغیر بہت سی فائلیں پڑھتا ہے | جب `knowledge-search` کو 15 سے زیادہ فائلیں ملیں |
| `vault-auditor` | vault کی صحت کی جانچ | طلب پر یا ہفتہ وار |
| `specialist-judge` | جج: ماہرین منتخب کرتا ہے اور ان کی رپورٹس ملاتا ہے | `specialist` کے ذریعے |
| `marketing-*` | BI، میڈیا، SEO، سوشل، منصوبہ بندی، کلائنٹ سروس، تخلیقی، پروڈکشن، آپریشنز | `specialist marketing` |
| `tech-*` | انجینئرنگ اور انفراسٹرکچر | `specialist tech` |
| `finance-*` | کنٹرولرشپ اور مالیاتی آپریشنز | `specialist finance` |
| `hr-*` | انسانی وسائل: CHRO، بزنس پارٹنر، بھرتی، تربیت، ثقافت | `specialist hr` |
| `dp-*` | عملہ انتظامیہ: تنخواہ، مراعات | `specialist dp` |
| `legal-*` | قانونی مشاورت اور تعمیل (DPO/LGPD) | `specialist legal` |
| `admin-*` | انتظامیہ اور سہولیات | `specialist admin` |

### شیڈول شدہ کام

سیٹ اپ انہیں آپ کے پلیٹ فارم کے شیڈولر سے یا ایک تیار cron سطر (`claude -p` / `codex exec`) سے شیڈول کرنے کی پیشکش کرتا ہے:

| کام | کب | Skill |
|------|------|------|
| Daily brief | صبح 8 بجے، کام کے دن | `daily-brief` |
| Weekly review | شام 5 بجے، جمعہ | `weekly-review` |
| میٹنگ ای میلز | ہر 2 گھنٹے | `process-meeting-emails` |
| vault آڈٹ | صبح 9 بجے، پیر | `vault-auditor` |

---

## آپ کا vault کیسے ترتیب دیا گیا ہے

Alembra یہ ڈھانچہ بناتا اور برقرار رکھتا ہے؛ آپ کے ایجنٹ کو معلوم ہوتا ہے کہ کون سی چیز کہاں جائے گی۔

```
AGENTS.md               ← vault کی ہدایات، ہر ایجنٹ پڑھتا ہے
CLAUDE.md               ← Claude کے لیے ایک سطر کا برج (@AGENTS.md)
clients/{client}/       ← ہر کلائنٹ کا ایک فولڈر
  {Client}.md           ← ڈیش بورڈ: رابطے، پروجیکٹس، صورتحال (+ Bases ویو)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← معاون دستاویزات
  Tasks {Client}.md     ← کھلے کام
products/               ← آپ کی پروڈکٹس (اگر ہوں)
operational/            ← اندرونی کام، سیٹ اپ
personal/               ← ذاتی پروجیکٹس اور اہداف
shared/                 ← ٹیمپلیٹس، Bases ویوز (.base)، منسلکات
inbox/                  ← بے ٹھکانہ چیزیں
archive/                ← مکمل شدہ: یہاں منتقل ہوتی ہیں، کبھی حذف نہیں ہوتیں
```

> 💡 **Obsidian میں:** تمام میٹنگز کو جدول کی صورت میں دیکھنے کے لیے `shared/bases/Meetings.base` کھولیں۔ کمیونٹی پلگ اِن **Tasks** انسٹال کریں تاکہ کاموں کی `📅` تاریخیں فلٹر اور یاد دہانی کے طور پر کام کریں۔

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Mind++ (1.x) سے Alembra 2.0 پر اپ گریڈ

v2.0.0 میں Mind++ کا نام بدل کر **Alembra** رکھ دیا گیا۔ یہ وہی پلگ اِن ہے: وہی اسکلز، وہی ایجنٹس، وہی vault فارمیٹ۔ **آپ کے نوٹس میں کوئی تبدیلی نہیں چاہیے۔** `Mind++` نام کا فولڈر، `# Mind++ — vault instructions` عنوان یا `mind-plus-plus-*` نام کے شیڈول شدہ کام پہلے کی طرح چلتے رہیں گے۔

- **Claude Code اور Claude ایپ (مارکیٹ پلیس سے):** مارکیٹ پلیس بتاتا ہے کہ `mind-plus-plus` اب `alembra` ہے، اور اگلی اپ ڈیٹ پر انسٹالیشن اور سیٹنگز خود منتقل ہو جاتی ہیں۔ فوراً کرنے کے لیے: `claude plugin marketplace update felipe-venturini`، پھر `/reload-plugins` یا ری اسٹارٹ۔
- **Claude ایپ (`.plugin` فائل سے):** [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) انسٹال کریں، پھر Mind++ ہٹا دیں تاکہ اسکلز دو بار نظر نہ آئیں۔
- **Codex:** `mind-plus-plus@felipe-venturini` 1.3.0 پر ہی رہے گا، کیونکہ Codex نام کی تبدیلی کو فالو نہیں کرتا: یہ کام کرتا رہے گا مگر مزید اپ ڈیٹس نہیں ملیں گی۔ 2.0 اور اس کے بعد کے لیے: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`۔
- **دیگر ایجنٹس (git clone):** ریپوزیٹری اب `felipe-venturini/alembra` ہے اور GitHub پرانا پتہ ری ڈائریکٹ کرتا ہے۔ `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- نیم اسپیس والے کمانڈز بدلتے ہیں: `/mind-plus-plus:daily-brief` کی جگہ `/alembra:daily-brief`۔ عام زبان کی درخواستیں پہلے کی طرح کام کرتی ہیں۔ سیٹ اپ اسکل اب `setup-alembra` ہے؛ `setup-mind-plus-plus` پورے 2.x میں متبادل نام کے طور پر رہے گا۔
- `Plugin "mind-plus-plus" not found in marketplace` نظر آ رہا ہے؟ آپ کا Claude Code نام بدلنے کی سپورٹ سے پرانا ہے: اسے اپ ڈیٹ کریں، یا `claude plugin uninstall mind-plus-plus@felipe-venturini` اور `claude plugin install alembra@felipe-venturini` چلائیں۔

---

## 1.2.x سے اپ گریڈ (CLAUDE.md ← AGENTS.md)

**کچھ نہیں ٹوٹے گا۔** v1.3.0 سے پہلے بنے vault اپنی ہدایات `CLAUDE.md` میں رکھتے ہیں، اور تمام اسکلز اسے پڑھتی رہتی ہیں۔ Codex اور دیگر ایجنٹس بھی آپ کا vault استعمال کر سکیں، اس کے لیے پلگ اِن اپ ڈیٹ کریں اور دوبارہ کہیں **"میرا سیکنڈ برین سیٹ اپ کرو"**۔ سیٹ اپ *پیشکش کرتا ہے* (کبھی مجبور نہیں کرتا) کہ آپ کی `CLAUDE.md` کو نئی `AGENTS.md` میں کاپی کیا جائے، `CLAUDE.md` کو `@AGENTS.md` برج کے طور پر رکھا جائے اور `archive/CLAUDE.pre-1.3.0.md` میں بیک اپ محفوظ کیا جائے۔

---

## رازداری

سب کچھ آپ کے کمپیوٹر پر رہتا ہے۔ Alembra آپ کا ڈیٹا کہیں نہیں بھیجتا۔ صرف آپ کا منتخب کردہ ماڈل فراہم کنندہ اور آپ کے فعال کیے گئے کنیکٹرز (مثلاً Gmail یا Google Calendar) شامل ہوتے ہیں، اور وہ اختیاری ہیں۔ آپ کی پروفائل vault کے پوشیدہ فولڈر `.auto-memory/` میں رہتی ہے۔

---

## عام سوالات

**کیا یہ Codex/ChatGPT کے ساتھ چلتا ہے یا صرف Claude کے ساتھ؟** دونوں کے ساتھ، اور Cursor، Copilot، Gemini CLI اور دیگر `AGENTS.md` سے مطابقت رکھنے والے ایجنٹس کے ساتھ بھی۔

**کیا یہ مفت ہے؟** ہاں، MIT لائسنس۔ آپ صرف اس AI ایجنٹ کی ادائیگی کرتے ہیں جو پہلے سے استعمال کر رہے ہیں۔

**کیا Markdown آنا ضروری ہے؟** نہیں۔ ایجنٹ آپ کے لیے لکھتا ہے۔

**کیا Obsidian کے بغیر چل سکتا ہے؟** ہاں، صرف فولڈر چاہیے، لیکن Obsidian کی پرزور سفارش ہے۔

**کیا یہ اردو میں کام کرتا ہے؟** ہاں۔ سیٹ اپ میں اپنی زبان بتائیں، ایجنٹ اسی میں لکھے گا۔ فولڈرز کے نام منتقلی کی آسانی کے لیے انگریزی میں رہتے ہیں۔

**میں پہلے سے Claude کے ساتھ Alembra استعمال کر رہا/رہی ہوں۔ کیا اپ ڈیٹ سے میرا vault خراب ہوگا؟** نہیں۔ دیکھیں [1.2.x سے اپ گریڈ](#upgrading)۔

مزید سوالات [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ) میں۔

---

## اعتراف

**شریک مصنفین:** [Felipe Venturini](https://github.com/felipe-venturini) اور [sioux1to1](https://github.com/sioux1to1)۔ [Obsidian](https://obsidian.md) کمیونٹی سے متاثر اور کھلے معیارات پر مبنی: [AGENTS.md](https://agents.md)، [Agent Skills](https://agentskills.io) اور [Agent Plugins](https://agent-plugins.org)۔

---

## آئندہ منصوبے

- ڈیمو ویڈیو اور Obsidian میں vault کے اسکرین شاٹس
- BI ماہرین کے لیے لائیو ڈیٹا (`~~analytics` کنیکٹرز)
- مزید ماہر شعبے اور تراجم: [تجویز دیں](https://github.com/felipe-venturini/alembra/issues/new/choose)

کیا ریلیز ہو چکا ہے، یہ [کھلے issues](https://github.com/felipe-venturini/alembra/issues) اور [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) میں دیکھیں۔

---

## تعاون کریں

Alembra اوپن سورس (MIT) ہے۔ خرابیاں اور آئیڈیاز ← [issue کھولیں](https://github.com/felipe-venturini/alembra/issues)۔ کوڈ ← [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md)۔ اگر Alembra آپ کے کام آیا تو GitHub پر ایک ⭐ دوسروں کو اسے ڈھونڈنے میں مدد دیتا ہے۔

🙌 **پہلی بار حصہ ڈال رہے ہیں؟** [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) یا [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) لیبل والا کوئی issue منتخب کریں۔ ترجمہ یا نیا ماہر شامل کرنا بہترین پہلا pull request ہے، اور دونوں کے لیے کوڈ لکھنے کی ضرورت نہیں۔

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## لائسنس

MIT: استعمال، ترمیم، تقسیم اور تجارتی استعمال کے لیے آزاد۔ دیکھیں [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)۔
