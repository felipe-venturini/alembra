<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — دماغ ثانٍ بالذكاء الاصطناعي لـ Obsidian (Claude Code وCodex وأي وكيل يدعم AGENTS.md)

**حوّل وكيل الذكاء الاصطناعي لديك إلى دماغ ثانٍ استباقي: محاضر الاجتماعات والمهام والإحاطات اليومية والقرارات، محفوظة كملفات Markdown بسيطة في خزنة Obsidian الخاصة بك.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 متوفر بـ: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **الوثائق والأدلة** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **الموقع** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **أصبح اسم Mind++ الآن Alembra.** الإضافة نفسها باسم جديد (v2.0.0). هل تستخدم Mind++ بالفعل؟ خزنتك لا تحتاج أي تغيير والتثبيت ينتقل تلقائيًا؛ راجع [الترقية من Mind++](#alembra-2).

**Alembra إضافة مجانية ومفتوحة المصدر تجعل Obsidian دماغًا ثانيًا بالذكاء الاصطناعي.** تعمل مع [Claude](https://claude.ai/download) (تطبيق سطح المكتب وClaude Code)، ومع [OpenAI Codex](https://developers.openai.com/codex)، ومع أي وكيل يقرأ [`AGENTS.md`](https://agents.md) و[Agent Skills](https://agentskills.io) مثل Cursor وGitHub Copilot وGemini CLI وغيرها. تحوّل الاجتماعات إلى ملاحظات منظمة، وتتابع التزاماتك لكل عميل ومشروع، وتقدّم لك إحاطة كل صباح ومراجعة كل أسبوع، وتسجّل القرارات بصيغة ADR، وتحيل أسئلة العمل إلى 68 متخصصًا يعملون للقراءة فقط. كل شيء يبقى بصيغة Markdown في خزنة [Obsidian](https://obsidian.md) تملكها أنت: بلا قاعدة بيانات، وبلا ارتهان لمزوّد، ولا ترسل الإضافة بياناتك إلى أي مكان.

**تنزيل → [أحدث إصدار](https://github.com/felipe-venturini/alembra/releases/latest)** · **التثبيت على → [دليل إضافات Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [وكلاء آخرون](#other-agents)**

| **+2,800** | **+100** | **0** | **+600,000** |
|:---:|:---:|:---:|:---:|
| تثبيت | مؤسسة | إلغاء تثبيت حتى الآن | تحميل دون أي خطأ |

<sub>إحصاءات إضافات Claude، من 20 سبتمبر إلى 16 ديسمبر 2026.</sub>

---

## لم تستخدم شيئًا كهذا من قبل؟ ابدأ هنا.

**Obsidian** تطبيق مجاني ([obsidian.md](https://obsidian.md)) يقرأ مجلدًا من الملفات النصية `.md` (Markdown) على حاسوبك ويعرضه كدفتر جميل مترابط. ولأن كل شيء نص بسيط، **تبقى ملاحظاتك ملكك إلى الأبد**: بلا اشتراك، وبلا مزوّد قد يختفي.

**وكيل الذكاء الاصطناعي** (Claude عبر [claude.ai/download](https://claude.ai/download) أو سطر الأوامر `claude`، أو Codex عبر تطبيق ChatGPT لسطح المكتب أو سطر الأوامر `codex`، أو غيرهما) يستطيع قراءة الملفات وكتابتها على حاسوبك. بعد تثبيت Alembra يتعلّم الوكيل طريقة محددة لتنظيم ملاحظاتك في ذلك المجلد: عندما تقول "كان عندي اجتماع مع أحمد"، يكتب المحضر ويستخرج المهام ويحدّث قائمة مهامك.

**لا تحتاج أن تكون مطوّرًا.** لا تحتاج إلى معرفة Git أو YAML. يتولى Alembra البنية، وأنت تتحدث مع وكيلك فقط.

> 💡 **ما هي "الطرفية"؟** هي التطبيق الذي تُكتب فيه الأوامر: **Terminal** على macOS و**PowerShell** على Windows. عندما ترى كتلة شيفرة في الأسفل، انسخها والصقها في الطرفية ثم اضغط Enter. إذا كنت تستخدم تطبيقات سطح المكتب فقط (Claude أو ChatGPT)، فلن تحتاجها إلا نادرًا.

---

## لماذا Alembra؟

- **بلا ارتهان لمزوّد**: بياناتك ملفات `.md` تُقرأ في أي محرر
- **بلا ارتهان لنموذج**: الخزنة نفسها تعمل مع Claude وCodex وأي وكيل متوافق مع `AGENTS.md`
- **الخصوصية افتراضيًا**: كل شيء يبقى في مجلدك على حاسوبك
- **مصمم لـ Obsidian**: خصائص مُصنّفة، وعروض **Bases** جاهزة (الاجتماعات والقرارات والأفكار ولكل عميل)، وقوالب، ومهام بصيغة **Tasks/Dataview**
- **الذكاء الاصطناعي يعالج وأنت تؤكد**: لا يُنقل شيء ولا يُحذف دون موافقتك
- **استباقي**: ينبّهك إلى المهام المتأخرة والعملاء الذين لم تتواصل معهم دون أن تسأل
- **متعدد اللغات**: يعمل باللغة التي تكتب بها

---

## يعمل مع

| المنصة | طريقة العمل | التثبيت |
|------|------|------|
| **Claude desktop** | إضافة (13 مهارة + 68 وكيلًا فرعيًا) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | إضافة عبر السوق (مهارات + وكلاء فرعيون) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | إضافة عبر السوق (مهارات) + 68 وكيلًا أصليًا لـ Codex | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

تُضبط الخزنة بملف **`AGENTS.md`**، وهو المعيار المفتوح الذي تقرؤه معظم الوكلاء، إضافة إلى ملف `CLAUDE.md` من سطر واحد يستورده كي يحمّل Claude التعليمات نفسها.

---

## شاهده أثناء العمل

تلصق نصًا مفرّغًا (أو تقول فقط *"كان عندي اجتماع مع ACME حول إطلاق الربع الأول: وافقوا على الميزانية، وسترسل Ana الخطة المعدّلة يوم الجمعة"*). يكتب Alembra ثلاثة أشياء:

**1. محضر الاجتماع** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. قائمة المهام** — يُضاف إلى `Tasks ACME.md` السطر `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`، بالصيغة التي تفهمها إضافة **Tasks** في Obsidian.

**3. لوحة العميل** — يُحدَّث `ACME.md` بـ *آخر اجتماع: [[2026-12-17 Q1 launch kickoff]]*، ويعرض جدول **Bases** المضمّن فيه كل اجتماعات ACME وقراراتها.

في صباح اليوم التالي، يعرض *"brief"* الجدول والمتأخر، وأن خطة Ana مستحقة يوم الجمعة.

---

## البدء السريع في 5 دقائق

### 1. ثبّت الأدوات

| الأداة | وظيفتها | Link |
|------|------|------|
| **وكيل ذكاء اصطناعي (مطلوب)** | يشغّل الإضافة؛ اختر واحدًا | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | متصفح مرئي لملاحظاتك (موصى به بشدة) | [obsidian.md](https://obsidian.md) |
| **المزامنة (اختياري)** | نسخ احتياطي ووصول من أي مكان: [Obsidian Git](https://github.com/Vinzent03/obsidian-git) أو Google Drive أو iCloud أو OneDrive أو Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. اختر مكان خزنتك

اختر مجلدًا على حاسوبك. ستُحفظ فيه كل الملاحظات والاجتماعات والقرارات.

- **الأسهل**: أنشئ مجلدًا مثل `~/Documents/Alembra`
- **مع نسخ احتياطي سحابي تلقائي**: أنشئه داخل مجلد متزامن (`~/Google Drive/Alembra` أو `~/OneDrive/Alembra` أو `~/Dropbox/Alembra` أو iCloud Drive)
- **للمستخدم المتقدم**: استخدم [Obsidian Git](https://github.com/Vinzent03/obsidian-git) لإدارة إصدارات الخزنة في مستودع GitHub خاص

### 3. ثبّت إضافة Alembra

<a id="claude-desktop-app"></a>
#### تطبيق Claude لسطح المكتب

**الموصى به — من دليل إضافات Claude الرسمي:** افتح **[Alembra في دليل إضافات Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** واضغط **تثبيت**. تصل التحديثات تلقائيًا.

**الخيار 1: من الملف**

1. نزّل الملف [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. افتح Claude ← **الإعدادات** ← **الإضافات**
3. اسحب ملف `.plugin` إلى اللوحة (أو انقر **التثبيت من ملف**)

**الخيار 2: من السوق (يتلقى التحديثات):** في Claude ← **الإعدادات** ← **الإضافات**، أضف سوقًا بهذا الرابط `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

داخل Claude Code (الإصدار 2.1.275 أو أحدث)، بخطوة واحدة:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

أو من الطرفية:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

أعد تشغيل Claude Code (`/quit` ثم افتحه مجددًا).

<a id="codex"></a>
#### Codex (CLI)

الصق في الطرفية:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

أو، بعد إضافة السوق، ثبّتها بالأمر `/plugins` داخل Codex.

**تطبيق Codex لسطح المكتب (ChatGPT / Codex):** يشارك التطبيق إعدادات الإضافات (`~/.codex`) مع سطر الأوامر. شغّل الأمرين أعلاه مرة واحدة في الطرفية، وأعد تشغيل التطبيق، فيظهر Alembra في **الإضافات**. استخدم المهارات بلغة طبيعية أو بإشارة `@alembra`.

<a id="codex-agents"></a>
##### ثبّت الوكلاء المتخصصين الـ 68 في Codex (موصى به)

إضافات Codex تثبّت المهارات لا الوكلاء، لذلك يوفّر Alembra وكلاءه بصيغة Codex الأصلية في [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents). اختر طريقة:

- **تلقائيًا:** داخل خزنتك، قل لـ Codex **"جهّز دماغي الثاني"** ووافق على عرض تثبيت الوكلاء. ينسخها الإعداد إلى `.codex/agents/` في الخزنة.
- **يدويًا، لهذه الخزنة فقط** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **يدويًا، لكل المشاريع:** انسخ الملفات نفسها إلى `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

لا توجد ذاكرة تخزين مؤقت للإضافة؟ شغّل `git clone https://github.com/felipe-venturini/alembra.git` وانسخ من `alembra/integrations/codex/agents/`. أعد تشغيل Codex واسأل *"ما وكلاء Alembra الذين يمكنك استخدامهم؟"*: يجب أن ترى أسماء مثل `vault-researcher`. ومن دون هذه الملفات يظل Alembra يعمل في Codex بوكلاء فرعيين عامّين.

<a id="other-agents"></a>
#### Gemini CLI

Alembra [إضافة لـ Gemini CLI](https://geminicli.com/docs/extensions/) (وتظهر أيضًا في [معرض الإضافات](https://geminicli.com/extensions/)). في الطرفية (خارج جلسة Gemini):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

وافق على التنبيه، ثم شغّل Gemini CLI من مجلد الـ vault (`cd ~/Documents/Alembra && gemini`). تحقّق عبر `/extensions list` (يجب أن يظهر **alembra** مع 13 skill) وقل **"set up my second brain"**.

- **التحديث:** `gemini extensions update alembra` (أو ثبّت مع `--auto-update`).
- **ما تحصل عليه:** 13 skill، وملف سياق يطلب من Gemini قراءة `AGENTS.md` في الـ vault، و68 متخصصًا كوكلاء فرعيين للقراءة فقط.
- **تعليمات الـ vault:** يقرأ Gemini CLI افتراضيًا `GEMINI.md` وليس `AGENTS.md`. يعرض الإعداد إنشاء `GEMINI.md` من سطر واحد (`@AGENTS.md`).
- **إلغاء التثبيت:** `gemini extensions uninstall alembra`. لا تُمسّ ملاحظاتك.

#### Cursor وCopilot وGemini CLI ووكلاء آخرون

أي وكيل متوافق مع [Agent Skills](https://agentskills.io) يستخدم مهارات Alembra مباشرة:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

راجع وثائق وكيلك لمعرفة مجلد المهارات الخاص به.

### 4. افتح وكيلك في مجلد الخزنة

- **تطبيقات سطح المكتب (Claude وChatGPT/Codex):** اختر مجلد الخطوة 2 مجلدًا للمشروع.
- **سطر الأوامر (`claude` و`codex`):** ادخل المجلد (`cd ~/Documents/Alembra`) وشغّل `claude` أو `codex` من هناك.

### 5. شغّل الإعداد

قل لوكيلك:

> **"جهّز دماغي الثاني"**

يسألك الإعداد عن سياقك (العملاء والمنتجات والأدوات)، وينشئ المجلدات، ويكتب ملف **`AGENTS.md`** مخصصًا لك (مع جسر `CLAUDE.md`)، وينشئ عروض Obsidian Bases وقوالب، ويعرض جدولة الإحاطة اليومية والمراجعة الأسبوعية.

### 6. ابدأ الاستخدام

- قل **"brief"** كل صباح ← جدول اليوم والمهام المتأخرة والمتابعات
- قل **"كان عندي اجتماع مع X"** بعد كل مكالمة ← يكتب الوكيل المحضر ويحدّث مهامك
- قل **"weekly review"** كل جمعة ← يلخّص الوكيل الأسبوع

---

## ماذا تتضمن الإضافة

### 13 مهارة

تتبع المهارات صيغة [Agent Skills](https://agentskills.io) المفتوحة وتعمل على كل المنصات أعلاه.

| Skill | وظيفتها | مثال |
|------|------|------|
| `setup-alembra` | ينشئ خزنتك من الصفر (أو يحدّث خزنة قائمة) | "جهّز دماغي الثاني" |
| `user-profile` | يحفظ ملفك المهني والشخصي | "حدّث ملفي الشخصي" |
| `new-meeting` | يحوّل النصوص المفرّغة أو الملاحظات إلى محاضر بمهام | "كان عندي اجتماع مع X" |
| `meeting-prep` | يحضّر لاجتماع: آخر المحاضر والمهام والمواضيع | "حضّر اجتماعي مع X" |
| `capture-idea` | تدوين سريع للأفكار مع تصنيف تلقائي | "دوّن هذا: …" |
| `new-decision` | يسجّل قرارًا (ADR) | "سجّل قرارًا" |
| `knowledge-search` | بحث في الخزنة مع خلاصة ومصادر | "ماذا أعرف عن X؟" |
| `stakeholder-update` | تقرير حالة لعميل أو مشروع | "حالة X" |
| `daily-brief` | إحاطة الصباح: الجدول والمتأخر والمتابعات | "brief" |
| `weekly-review` | ختام الجمعة: ما أُنجز وما هو معرّض للخطر وما التالي | "weekly review" |
| `process-inbox` | يفرز الملفات بلا وجهة، بعد تأكيدك | "عالج صندوق الوارد" |
| `process-meeting-emails` | رسائل Gemini / Fireflies / Otter ← محاضر اجتماعات | "عالج رسائل الاجتماعات" |
| `specialist` | يحيل السؤال إلى متخصصين مع حَكَم يوازن بينهم | "/specialist marketing …" |

### 68 وكيلًا

الوكلاء عمليات فرعية مستقلة تعمل للقراءة فقط. يشغّلها Claude Code كوكلاء فرعيين أصليين؛ وفي Codex تُثبَّت كوكلاء أصليين (انظر أعلاه)؛ وعلى المنصات الأخرى تشغّلها مهارتا `specialist` و`knowledge-search` كوكلاء فرعيين عامّين أو داخل المحادثة.

| الوكيل | وظيفتها | متى |
|------|------|------|
| `vault-researcher` | يقرأ ملفات كثيرة دون إثقال المحادثة | عندما يجد `knowledge-search` أكثر من 15 ملفًا |
| `vault-auditor` | فحص سلامة الخزنة | عند الطلب أو أسبوعيًا |
| `specialist-judge` | حَكَم: يختار المتخصصين ويوفّق بين تقاريرهم | عبر `specialist` |
| `marketing-*` | ذكاء الأعمال، الإعلام، SEO، التواصل الاجتماعي، التخطيط، خدمة العملاء، الإبداع، الإنتاج، العمليات | `specialist marketing` |
| `tech-*` | الهندسة والبنية التحتية | `specialist tech` |
| `finance-*` | الرقابة المالية والعمليات المالية | `specialist finance` |
| `hr-*` | الموارد البشرية: CHRO، شريك الأعمال، التوظيف، التدريب، الثقافة | `specialist hr` |
| `dp-*` | شؤون الموظفين: الرواتب والمزايا | `specialist dp` |
| `legal-*` | الاستشارات القانونية والامتثال (DPO/LGPD) | `specialist legal` |
| `admin-*` | الإدارة والمرافق | `specialist admin` |

### المهام المجدولة

يعرض الإعداد جدولتها بأداة الجدولة في منصتك أو بسطر cron جاهز (`claude -p` / `codex exec`):

| المهمة | متى | Skill |
|------|------|------|
| Daily brief | 8:00، أيام العمل | `daily-brief` |
| Weekly review | 17:00، الجمعة | `weekly-review` |
| رسائل الاجتماعات | كل ساعتين | `process-meeting-emails` |
| تدقيق الخزنة | 9:00، الاثنين | `vault-auditor` |

---

## كيف تُنظَّم خزنتك

ينشئ Alembra هذه البنية ويحافظ عليها؛ ويعرف وكيلك أين يذهب كل شيء.

```
AGENTS.md               ← تعليمات الخزنة، يقرؤها أي وكيل
CLAUDE.md               ← جسر من سطر واحد (@AGENTS.md) لـ Claude
clients/{client}/       ← مجلد لكل عميل
  {Client}.md           ← لوحة: جهات الاتصال والمشاريع والحالة (+ عرض Bases)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← مستندات مرجعية
  Tasks {Client}.md     ← المهام المفتوحة
products/               ← منتجاتك (إن وُجدت)
operational/            ← العمل الداخلي والإعداد
personal/               ← المشاريع والأهداف الشخصية
shared/                 ← القوالب وعروض Bases (.base) والمرفقات
inbox/                  ← عناصر بلا وجهة
archive/                ← ما انتهى: يُنقل إلى هنا ولا يُحذف أبدًا
```

> 💡 **في Obsidian:** افتح `shared/bases/Meetings.base` لترى كل الاجتماعات في جدول. ثبّت إضافة المجتمع **Tasks** كي تعمل تواريخ الاستحقاق `📅` في المهام كمرشّحات وتذكيرات.

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## الترقية من Mind++ (1.x) إلى Alembra 2.0

تغيّر اسم Mind++ إلى **Alembra** في الإصدار v2.0.0. إنها الإضافة نفسها: المهارات نفسها والوكلاء أنفسهم وتنسيق الخزنة نفسه. **ملاحظاتك لا تحتاج أي تغيير.** المجلد المسمى `Mind++` والعنوان `# Mind++ — vault instructions` والمهام المجدولة `mind-plus-plus-*` تواصل العمل كما هي.

- **Claude Code وتطبيق Claude (من السوق):** يُبلغ السوق أن `mind-plus-plus` أصبح `alembra`، فينتقل التثبيت والإعدادات تلقائيًا عند التحديث التالي. للتعجيل: `claude plugin marketplace update felipe-venturini`، ثم `/reload-plugins` أو أعد التشغيل.
- **تطبيق Claude (من ملف `.plugin`):** ثبّت [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) ثم أزل Mind++ حتى لا تظهر المهارات مرتين.
- **Codex:** يبقى `mind-plus-plus@felipe-venturini` على الإصدار 1.3.0 لأن Codex لا يتتبع إعادة التسمية: يواصل العمل لكن دون تحديثات جديدة. للحصول على 2.0 وما بعده: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`.
- **وكلاء آخرون (git clone):** انتقل المستودع إلى `felipe-venturini/alembra` ويعيد GitHub توجيه العنوان القديم. `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- تتغير الأوامر ذات النطاق: `/alembra:daily-brief` بدلًا من `/mind-plus-plus:daily-brief`. الطلبات باللغة الطبيعية تبقى كما هي. أصبحت مهارة الإعداد `setup-alembra`، ويبقى `setup-mind-plus-plus` اسمًا بديلًا طوال 2.x.
- تظهر لك الرسالة `Plugin "mind-plus-plus" not found in marketplace`؟ إصدار Claude Code لديك أقدم من دعم إعادة التسمية: حدّثه، أو شغّل `claude plugin uninstall mind-plus-plus@felipe-venturini` ثم `claude plugin install alembra@felipe-venturini`.

---

## الترقية من 1.2.x (CLAUDE.md ← AGENTS.md)

**لن يتعطل شيء.** الخزائن التي أُنشئت قبل الإصدار 1.3.0 تحفظ تعليماتها في `CLAUDE.md`، وكل المهارات تواصل قراءته. لكي يستخدم Codex والوكلاء الآخرون خزنتك أيضًا، حدّث الإضافة وقل مجددًا **"جهّز دماغي الثاني"**. *يعرض* الإعداد (دون أن يفرض أبدًا) نسخ `CLAUDE.md` إلى ملف `AGENTS.md` جديد، وإبقاء `CLAUDE.md` جسرًا `@AGENTS.md`، وحفظ نسخة احتياطية في `archive/CLAUDE.pre-1.3.0.md`.

---

## الخصوصية

كل شيء يبقى على حاسوبك. لا يرسل Alembra بياناتك إلى أي مكان. لا يشارك إلا مزوّد النموذج الذي اخترته والموصلات التي تفعّلها (مثل Gmail أو Google Calendar)، وهي اختيارية. يُحفظ ملفك الشخصي في المجلد المخفي `.auto-memory/` داخل الخزنة.

---

## أسئلة شائعة

**هل يعمل مع Codex/ChatGPT أم مع Claude فقط؟** مع الاثنين، ومع Cursor وCopilot وGemini CLI ووكلاء آخرين متوافقين مع `AGENTS.md`.

**هل هو مجاني؟** نعم، برخصة MIT. تدفع فقط مقابل وكيل الذكاء الاصطناعي الذي تستخدمه أصلًا.

**هل أحتاج إلى معرفة Markdown؟** لا. يكتبه الوكيل نيابة عنك.

**هل يمكن استخدامه دون Obsidian؟** نعم، يحتاج إلى المجلد فقط، لكن Obsidian موصى به بشدة.

**هل يعمل بالعربية؟** نعم. حدّد لغتك أثناء الإعداد وسيكتب الوكيل بها. تبقى أسماء المجلدات بالإنجليزية لسهولة النقل.

**أستخدم Alembra مع Claude بالفعل. هل تُفسد الترقية خزنتي؟** لا. انظر [الترقية من 1.2.x](#upgrading).

مزيد من الأسئلة في [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

---

## الشكر

**المؤلفان المشاركان:** [Felipe Venturini](https://github.com/felipe-venturini) و[sioux1to1](https://github.com/sioux1to1). مستوحى من مجتمع [Obsidian](https://obsidian.md) ومبني على معايير مفتوحة: [AGENTS.md](https://agents.md) و[Agent Skills](https://agentskills.io) و[Agent Plugins](https://agent-plugins.org).

---

## خارطة الطريق

- فيديو توضيحي ولقطات شاشة للخزنة في Obsidian
- بيانات مباشرة لمتخصصي ذكاء الأعمال (موصلات `~~analytics`)
- مجالات متخصصين وترجمات إضافية: [اقترح واحدًا](https://github.com/felipe-venturini/alembra/issues/new/choose)

لمعرفة ما صدر بالفعل، راجع [الـ issues المفتوحة](https://github.com/felipe-venturini/alembra/issues) و[CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md).

---

## المساهمة

Alembra مفتوح المصدر (MIT). الأخطاء والأفكار ← [افتح issue](https://github.com/felipe-venturini/alembra/issues). الشيفرة ← [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md). إذا أفادك Alembra، فإن ⭐ على GitHub تساعد الآخرين على العثور عليه.

🙌 **أول مساهمة لك؟** اختر issue عليها وسم [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) أو [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). الترجمة أو إضافة متخصص جديد بداية ممتازة لأول pull request، ولا يتطلّب أيٌّ منهما كتابة كود.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## الترخيص

MIT: حر للاستخدام والتعديل والتوزيع والاستخدام التجاري. انظر [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE).
