<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — Obsidian के लिए AI सेकंड ब्रेन (Claude Code, Codex और कोई भी AGENTS.md एजेंट)

**अपने AI एजेंट को एक सक्रिय सेकंड ब्रेन बनाइए: मीटिंग नोट्स, काम, रोज़ की ब्रीफ़िंग और फ़ैसले, सब आपके अपने Obsidian vault में सादे Markdown के रूप में सहेजे जाते हैं।**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 इन भाषाओं में उपलब्ध: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **दस्तावेज़ और गाइड** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **वेबसाइट** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ का नाम अब Alembra है।** वही प्लगइन, नया नाम (v2.0.0)। पहले से Mind++ इस्तेमाल करते हैं? आपके vault में कोई बदलाव नहीं चाहिए और इंस्टॉलेशन अपने-आप माइग्रेट हो जाता है; देखें [Mind++ से अपग्रेड](#alembra-2)।

**Alembra Obsidian के लिए एक मुफ़्त और ओपन-सोर्स AI सेकंड ब्रेन प्लगइन है।** यह [Claude](https://claude.ai/download) (डेस्कटॉप ऐप और Claude Code), [OpenAI Codex](https://developers.openai.com/codex) और हर उस एजेंट के साथ काम करता है जो [`AGENTS.md`](https://agents.md) और [Agent Skills](https://agentskills.io) पढ़ता है: Cursor, GitHub Copilot, Gemini CLI और दूसरे। यह मीटिंग को व्यवस्थित नोट्स में बदलता है, हर क्लाइंट और प्रोजेक्ट के लिए आपके वादों पर नज़र रखता है, हर सुबह ब्रीफ़िंग और हर हफ़्ते समीक्षा देता है, फ़ैसलों को ADR के रूप में दर्ज करता है और कारोबारी सवालों को 68 केवल-पढ़ने वाले विशेषज्ञों तक पहुँचाता है। सब कुछ आपके अपने [Obsidian](https://obsidian.md) vault में Markdown के रूप में रहता है: कोई डेटाबेस नहीं, किसी कंपनी पर निर्भरता नहीं, और प्लगइन आपका डेटा कहीं नहीं भेजता।

**डाउनलोड करें → [नवीनतम रिलीज़](https://github.com/felipe-venturini/alembra/releases/latest)** · **इसके लिए इंस्टॉल करें → [Claude प्लगइन डायरेक्टरी](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [दूसरे एजेंट](#other-agents)**

| **2,800+** | **100+** | **0** | **600,000+** |
|:---:|:---:|:---:|:---:|
| इंस्टॉल | संगठन | अनइंस्टॉल अब तक | लोड, शून्य त्रुटि |

<sub>Claude प्लगइन एनालिटिक्स, 20 सितंबर – 16 दिसंबर 2026।</sub>

---

## पहली बार इस्तेमाल कर रहे हैं? यहाँ से शुरू करें।

**Obsidian** एक मुफ़्त ऐप है ([obsidian.md](https://obsidian.md)) जो आपके कंप्यूटर पर `.md` (Markdown) टेक्स्ट फ़ाइलों वाले एक फ़ोल्डर को पढ़कर उसे सुंदर, आपस में जुड़ी नोटबुक की तरह दिखाता है। क्योंकि सब कुछ सादा टेक्स्ट है, **आपके नोट्स हमेशा आपके रहते हैं**: न सदस्यता, न कोई कंपनी जो बंद हो जाए।

**AI एजेंट** (Claude: [claude.ai/download](https://claude.ai/download) या कमांड लाइन `claude`; Codex: ChatGPT डेस्कटॉप ऐप या कमांड लाइन `codex`; या कोई और) आपके कंप्यूटर पर फ़ाइलें पढ़ और लिख सकता है। Alembra इंस्टॉल करने पर एजेंट उस फ़ोल्डर में नोट्स व्यवस्थित करने का एक तय तरीका सीख लेता है: जब आप कहते हैं "मेरी रवि के साथ मीटिंग हुई", तो वह मीटिंग नोट लिखता है, काम निकालता है और आपकी कामों की सूची अपडेट करता है।

**आपको डेवलपर होने की ज़रूरत नहीं है।** Git या YAML जानने की ज़रूरत नहीं है। ढाँचा Alembra संभालता है; आप बस अपने एजेंट से बात करते हैं।

> 💡 **"टर्मिनल" क्या है?** वह ऐप जिसमें कमांड टाइप की जाती हैं: macOS पर **Terminal**, Windows पर **PowerShell**। नीचे कोई कोड ब्लॉक दिखे तो उसे कॉपी करें, टर्मिनल में पेस्ट करें और Enter दबाएँ। अगर आप सिर्फ़ डेस्कटॉप ऐप (Claude या ChatGPT) इस्तेमाल करते हैं, तो इसकी ज़रूरत बहुत कम पड़ेगी।

---

## Alembra क्यों?

- **किसी कंपनी पर निर्भरता नहीं**: आपका डेटा `.md` फ़ाइलें हैं, जो किसी भी एडिटर में खुलती हैं
- **किसी मॉडल पर निर्भरता नहीं**: एक ही vault Claude, Codex और हर `AGENTS.md`-संगत एजेंट के साथ चलता है
- **डिफ़ॉल्ट रूप से निजी**: सब कुछ आपके कंप्यूटर पर, आपके फ़ोल्डर में रहता है
- **Obsidian के अनुरूप**: टाइप वाली प्रॉपर्टीज़, तैयार **Bases** व्यू (मीटिंग, फ़ैसले, आइडिया, क्लाइंट के अनुसार), टेम्पलेट और **Tasks/Dataview** फ़ॉर्मैट में काम
- **AI काम करता है, आप पुष्टि करते हैं**: आपकी मंज़ूरी के बिना कुछ भी हटाया या खिसकाया नहीं जाता
- **सक्रिय**: बिना पूछे बताता है कि कौन-से काम देर से हैं और किन क्लाइंट से संपर्क नहीं हुआ
- **बहुभाषी**: आप जिस भाषा में लिखते हैं, उसी में काम करता है

---

## इनके साथ काम करता है

| प्लेटफ़ॉर्म | कैसे काम करता है | इंस्टॉल |
|------|------|------|
| **Claude desktop** | प्लगइन (13 स्किल + 68 सब-एजेंट) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | मार्केटप्लेस से प्लगइन (स्किल + सब-एजेंट) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | मार्केटप्लेस से प्लगइन (स्किल) + 68 नेटिव Codex एजेंट | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

vault को एक **`AGENTS.md`** फ़ाइल से सेट किया जाता है, जो ज़्यादातर एजेंट पढ़ने वाला खुला मानक है, और साथ में एक लाइन की `CLAUDE.md` होती है जो उसे इम्पोर्ट करती है ताकि Claude भी वही निर्देश लोड करे।

---

## इसे काम करते देखें

आप एक ट्रांसक्रिप्ट पेस्ट करते हैं (या बस कहते हैं *"मेरी ACME के साथ Q1 लॉन्च पर मीटिंग हुई: बजट मंज़ूर हुआ, Ana शुक्रवार तक संशोधित प्लान भेजेगी"*)। Alembra तीन चीज़ें लिखता है:

**1. मीटिंग नोट** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. कामों की सूची** — `Tasks ACME.md` में `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19` जुड़ता है, उस फ़ॉर्मैट में जिसे Obsidian का **Tasks** प्लगइन समझता है।

**3. क्लाइंट डैशबोर्ड** — `ACME.md` में *पिछली मीटिंग: [[2026-12-17 Q1 launch kickoff]]* लिखा जाता है, और उसमें जुड़ी **Bases** टेबल ACME की सारी मीटिंग और फ़ैसले दिखाती है।

अगली सुबह *"brief"* कैलेंडर, देर से चल रहे काम, और यह दिखाता है कि Ana का प्लान शुक्रवार को आना है।

---

## 5 मिनट में शुरुआत

### 1. टूल इंस्टॉल करें

| टूल | काम | Link |
|------|------|------|
| **AI एजेंट (ज़रूरी)** | प्लगइन चलाता है; कोई एक चुनें | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | आपके नोट्स देखने का विज़ुअल ब्राउज़र (ज़ोरदार सिफ़ारिश) | [obsidian.md](https://obsidian.md) |
| **सिंक (वैकल्पिक)** | बैकअप और कहीं से भी पहुँच: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive या Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. तय करें कि vault कहाँ रहेगा

अपने कंप्यूटर पर एक फ़ोल्डर चुनें। आपके सारे नोट्स, मीटिंग और फ़ैसले यहीं सहेजे जाएँगे।

- **सबसे आसान**: `~/Documents/Alembra` जैसा एक फ़ोल्डर बनाएँ
- **अपने-आप क्लाउड बैकअप के साथ**: इसे किसी सिंक फ़ोल्डर में बनाएँ (`~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` या iCloud Drive)
- **अनुभवी उपयोगकर्ता**: vault को निजी GitHub रिपॉज़िटरी में वर्ज़न करने के लिए [Obsidian Git](https://github.com/Vinzent03/obsidian-git) इस्तेमाल करें

### 3. Alembra प्लगइन इंस्टॉल करें

<a id="claude-desktop-app"></a>
#### Claude डेस्कटॉप ऐप

**सुझाया गया — Claude की आधिकारिक प्लगइन डायरेक्टरी से:** **[Claude प्लगइन डायरेक्टरी में Alembra](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** खोलें और **Install** पर क्लिक करें। अपडेट अपने-आप आते हैं।

**विकल्प 1: फ़ाइल से**

1. फ़ाइल डाउनलोड करें [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Claude खोलें → **Settings** → **Plugins**
3. `.plugin` फ़ाइल को पैनल में खींचकर छोड़ें (या **Install from file** पर क्लिक करें)

**विकल्प 2: मार्केटप्लेस से (अपडेट मिलते रहते हैं):** Claude → **Settings** → **Plugins** में इस URL से एक मार्केटप्लेस जोड़ें `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Claude Code (v2.1.275+) के अंदर, एक ही कदम में:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

या टर्मिनल से:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Claude Code को दोबारा शुरू करें (`/quit` करके फिर खोलें)।

<a id="codex"></a>
#### Codex (CLI)

टर्मिनल में पेस्ट करें:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

या मार्केटप्लेस जोड़ने के बाद Codex के अंदर `/plugins` से इंस्टॉल करें।

**Codex डेस्कटॉप ऐप (ChatGPT / Codex):** ऐप और कमांड लाइन एक ही प्लगइन कॉन्फ़िगरेशन (`~/.codex`) इस्तेमाल करते हैं। ऊपर की दोनों कमांड एक बार टर्मिनल में चलाएँ, ऐप दोबारा शुरू करें, और Alembra **Plugins** में दिखेगा। स्किल को सामान्य भाषा में या `@alembra` का ज़िक्र करके इस्तेमाल करें।

<a id="codex-agents"></a>
##### Codex में 68 विशेषज्ञ एजेंट इंस्टॉल करें (सिफ़ारिश)

Codex प्लगइन स्किल तो इंस्टॉल करते हैं पर एजेंट नहीं, इसलिए Alembra अपने एजेंट Codex के नेटिव फ़ॉर्मैट में [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents) में देता है। कोई एक तरीका चुनें:

- **अपने-आप:** अपने vault में Codex से कहें **"मेरा सेकंड ब्रेन सेट करो"** और एजेंट इंस्टॉल करने का प्रस्ताव मान लें। सेटअप उन्हें vault के `.codex/agents/` में कॉपी कर देता है।
- **हाथ से, सिर्फ़ इस vault के लिए** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **हाथ से, सभी प्रोजेक्ट के लिए:** यही फ़ाइलें `~/.codex/agents/` में कॉपी करें।
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

प्लगइन कैश नहीं है? `git clone https://github.com/felipe-venturini/alembra.git` चलाएँ और `alembra/integrations/codex/agents/` से कॉपी करें। Codex दोबारा शुरू करें और पूछें *"तुम Alembra के कौन-से एजेंट इस्तेमाल कर सकते हो?"*: आपको `vault-researcher` जैसे नाम दिखने चाहिए। इन फ़ाइलों के बिना भी Alembra Codex में सामान्य सब-एजेंट के साथ काम करता है।

<a id="other-agents"></a>
#### Gemini CLI

Alembra एक [Gemini CLI एक्सटेंशन](https://geminicli.com/docs/extensions/) है (यह [एक्सटेंशन गैलरी](https://geminicli.com/extensions/) में भी है)। टर्मिनल में (Gemini सेशन के बाहर):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

पुष्टि करें, फिर अपने vault फ़ोल्डर से Gemini CLI शुरू करें (`cd ~/Documents/Alembra && gemini`)। `/extensions list` से जाँचें (**alembra** 13 skills के साथ दिखना चाहिए) और कहें **"set up my second brain"**।

- **अपडेट:** `gemini extensions update alembra` (या `--auto-update` के साथ इंस्टॉल करें)।
- **क्या मिलता है:** 13 skills, एक कॉन्टेक्स्ट फ़ाइल जो Gemini से vault की `AGENTS.md` पढ़वाती है, और 68 विशेषज्ञ केवल-पढ़ने वाले सब-एजेंट के रूप में।
- **Vault निर्देश:** Gemini CLI डिफ़ॉल्ट रूप से `GEMINI.md` पढ़ता है, `AGENTS.md` नहीं। सेटअप एक-लाइन `GEMINI.md` (`@AGENTS.md`) बनाने की पेशकश करता है।
- **अनइंस्टॉल:** `gemini extensions uninstall alembra`। आपके नोट्स नहीं छुए जाते।

#### Cursor, Copilot, Gemini CLI और दूसरे एजेंट

कोई भी [Agent Skills](https://agentskills.io)-संगत एजेंट Alembra की स्किल सीधे इस्तेमाल करता है:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

स्किल फ़ोल्डर कहाँ है, यह अपने एजेंट के दस्तावेज़ में देखें।

### 4. अपने एजेंट को vault फ़ोल्डर में खोलें

- **डेस्कटॉप ऐप (Claude, ChatGPT/Codex):** कदम 2 वाला फ़ोल्डर प्रोजेक्ट फ़ोल्डर के रूप में चुनें।
- **कमांड लाइन (`claude`, `codex`):** फ़ोल्डर में जाएँ (`cd ~/Documents/Alembra`) और वहीं से `claude` या `codex` चलाएँ।

### 5. सेटअप चलाएँ

अपने एजेंट से कहें:

> **"मेरा सेकंड ब्रेन सेट करो"**

सेटअप आपके संदर्भ (क्लाइंट, प्रोडक्ट, टूल) के बारे में पूछता है, फ़ोल्डर बनाता है, आपके लिए एक **`AGENTS.md`** (और `CLAUDE.md` ब्रिज) लिखता है, Obsidian Bases व्यू और टेम्पलेट बनाता है, और रोज़ की ब्रीफ़िंग व हफ़्ते की समीक्षा शेड्यूल करने का प्रस्ताव देता है।

### 6. इस्तेमाल शुरू करें

- हर सुबह **"brief"** कहें → आज का कैलेंडर, देर से चल रहे काम और फ़ॉलो-अप
- हर कॉल के बाद **"मेरी X के साथ मीटिंग हुई"** कहें → एजेंट नोट लिखता है और आपके काम अपडेट करता है
- हर शुक्रवार **"weekly review"** कहें → एजेंट पूरे हफ़्ते का सार देता है

---

## प्लगइन में क्या है

### 13 स्किल

स्किल खुले [Agent Skills](https://agentskills.io) फ़ॉर्मैट में हैं और ऊपर के सभी प्लेटफ़ॉर्म पर चलती हैं।

| Skill | काम | उदाहरण |
|------|------|------|
| `setup-alembra` | शुरू से vault बनाता है (या पुराने को अपडेट करता है) | "मेरा सेकंड ब्रेन सेट करो" |
| `user-profile` | आपकी पेशेवर और निजी प्रोफ़ाइल सहेजता है | "मेरी प्रोफ़ाइल अपडेट करो" |
| `new-meeting` | ट्रांसक्रिप्ट या नोट्स को कामों सहित मीटिंग नोट में बदलता है | "मेरी X के साथ मीटिंग हुई" |
| `meeting-prep` | मीटिंग की तैयारी: पिछले नोट्स, काम, मुद्दे | "X के साथ मीटिंग की तैयारी करो" |
| `capture-idea` | आइडिया तुरंत दर्ज करता है, अपने-आप छाँटकर | "यह लिख लो: …" |
| `new-decision` | फ़ैसला (ADR) दर्ज करता है | "एक फ़ैसला दर्ज करो" |
| `knowledge-search` | vault में खोज, सार और स्रोतों के साथ | "X के बारे में मुझे क्या पता है?" |
| `stakeholder-update` | क्लाइंट या प्रोजेक्ट की स्थिति रिपोर्ट | "X की स्थिति" |
| `daily-brief` | सुबह की ब्रीफ़िंग: कैलेंडर, देरी, फ़ॉलो-अप | "brief" |
| `weekly-review` | शुक्रवार का सार: पूरा हुआ, जोखिम में, आगे | "weekly review" |
| `process-inbox` | बिना ठिकाने की फ़ाइलें आपकी पुष्टि से छाँटता है | "इनबॉक्स प्रोसेस करो" |
| `process-meeting-emails` | Gemini / Fireflies / Otter ईमेल → मीटिंग नोट | "मीटिंग ईमेल प्रोसेस करो" |
| `specialist` | सवाल विशेषज्ञों को भेजता है, एक जज फ़ैसला करता है | "/specialist marketing …" |

### 68 एजेंट

एजेंट स्वायत्त, केवल-पढ़ने वाली उप-प्रक्रियाएँ हैं। Claude Code इन्हें नेटिव सब-एजेंट की तरह चलाता है; Codex में ये नेटिव एजेंट के रूप में इंस्टॉल होते हैं (ऊपर देखें); दूसरे प्लेटफ़ॉर्म पर `specialist` और `knowledge-search` स्किल इन्हें सामान्य सब-एजेंट के रूप में या बातचीत के अंदर ही चलाती हैं।

| एजेंट | काम | कब |
|------|------|------|
| `vault-researcher` | बातचीत को भरे बिना बहुत-सी फ़ाइलें पढ़ता है | जब `knowledge-search` को 15 से ज़्यादा फ़ाइलें मिलें |
| `vault-auditor` | vault की सेहत की जाँच | माँगने पर या हर हफ़्ते |
| `specialist-judge` | जज: विशेषज्ञ चुनता है और उनकी रिपोर्ट मिलाता है | `specialist` के ज़रिए |
| `marketing-*` | BI, मीडिया, SEO, सोशल, प्लानिंग, क्लाइंट सर्विस, क्रिएटिव, प्रोडक्शन, ऑपरेशंस | `specialist marketing` |
| `tech-*` | इंजीनियरिंग और इन्फ़्रास्ट्रक्चर | `specialist tech` |
| `finance-*` | कंट्रोलरशिप और वित्तीय संचालन | `specialist finance` |
| `hr-*` | HR: CHRO, बिज़नेस पार्टनर, भर्ती, प्रशिक्षण, संस्कृति | `specialist hr` |
| `dp-*` | कर्मचारी प्रशासन: वेतन, लाभ | `specialist dp` |
| `legal-*` | कानूनी सलाह और अनुपालन (DPO/LGPD) | `specialist legal` |
| `admin-*` | प्रशासन और सुविधाएँ | `specialist admin` |

### शेड्यूल किए गए काम

सेटअप इन्हें आपके प्लेटफ़ॉर्म के शेड्यूलर से या एक तैयार cron लाइन (`claude -p` / `codex exec`) से शेड्यूल करने का प्रस्ताव देता है:

| काम | कब | Skill |
|------|------|------|
| Daily brief | सुबह 8 बजे, कार्यदिवस | `daily-brief` |
| Weekly review | शाम 5 बजे, शुक्रवार | `weekly-review` |
| मीटिंग ईमेल | हर 2 घंटे | `process-meeting-emails` |
| vault ऑडिट | सुबह 9 बजे, सोमवार | `vault-auditor` |

---

## आपका vault कैसे व्यवस्थित है

Alembra यह ढाँचा बनाता और संभालता है; आपके एजेंट को पता होता है कि कौन-सी चीज़ कहाँ जाएगी।

```
AGENTS.md               ← vault के निर्देश, जिन्हें हर एजेंट पढ़ता है
CLAUDE.md               ← Claude के लिए एक लाइन का ब्रिज (@AGENTS.md)
clients/{client}/       ← हर क्लाइंट का एक फ़ोल्डर
  {Client}.md           ← डैशबोर्ड: संपर्क, प्रोजेक्ट, स्थिति (+ Bases व्यू)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← सहायक दस्तावेज़
  Tasks {Client}.md     ← खुले काम
products/               ← आपके प्रोडक्ट (अगर हों)
operational/            ← अंदरूनी काम, सेटअप
personal/               ← निजी प्रोजेक्ट और लक्ष्य
shared/                 ← टेम्पलेट, Bases व्यू (.base), अटैचमेंट
inbox/                  ← बिना ठिकाने की चीज़ें
archive/                ← बंद चीज़ें: यहाँ ले जाई जाती हैं, कभी हटाई नहीं जातीं
```

> 💡 **Obsidian में:** सभी मीटिंग को टेबल के रूप में देखने के लिए `shared/bases/Meetings.base` खोलें। कम्युनिटी प्लगइन **Tasks** इंस्टॉल करें ताकि कामों की `📅` तारीखें फ़िल्टर और रिमाइंडर की तरह काम करें।

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Mind++ (1.x) से Alembra 2.0 पर अपग्रेड

v2.0.0 में Mind++ का नाम बदलकर **Alembra** कर दिया गया। यह वही प्लगइन है: वही स्किल, वही एजेंट, वही vault फ़ॉर्मेट। **आपके नोट्स में कोई बदलाव नहीं चाहिए।** `Mind++` नाम का फ़ोल्डर, `# Mind++ — vault instructions` शीर्षक या `mind-plus-plus-*` नाम के शेड्यूल्ड टास्क पहले की तरह काम करते रहेंगे।

- **Claude Code और Claude ऐप (मार्केटप्लेस से):** मार्केटप्लेस बताता है कि `mind-plus-plus` अब `alembra` है, और अगले अपडेट पर इंस्टॉलेशन व सेटिंग्स अपने-आप माइग्रेट हो जाती हैं। तुरंत करने के लिए: `claude plugin marketplace update felipe-venturini`, फिर `/reload-plugins` या रीस्टार्ट।
- **Claude ऐप (`.plugin` फ़ाइल से):** [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) इंस्टॉल करें और Mind++ हटा दें ताकि स्किल दो बार न दिखें।
- **Codex:** `mind-plus-plus@felipe-venturini` 1.3.0 पर ही रहेगा, क्योंकि Codex नाम-बदलाव को फ़ॉलो नहीं करता: यह काम करता रहेगा, पर आगे अपडेट नहीं मिलेंगे। 2.0 और आगे के लिए: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`।
- **अन्य एजेंट (git clone):** रिपॉज़िटरी अब `felipe-venturini/alembra` है और GitHub पुराने पते को रीडायरेक्ट करता है। `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- नेमस्पेस वाले कमांड बदलते हैं: `/mind-plus-plus:daily-brief` की जगह `/alembra:daily-brief`। सामान्य भाषा के अनुरोध वैसे ही काम करते हैं। सेटअप स्किल अब `setup-alembra` है; `setup-mind-plus-plus` 2.x में उपनाम के रूप में बना रहेगा।
- `Plugin "mind-plus-plus" not found in marketplace` दिख रहा है? आपका Claude Code नाम-बदलाव सपोर्ट से पुराना है: उसे अपडेट करें, या `claude plugin uninstall mind-plus-plus@felipe-venturini` और `claude plugin install alembra@felipe-venturini` चलाएँ।

---

## 1.2.x से अपग्रेड करें (CLAUDE.md → AGENTS.md)

**कुछ नहीं टूटेगा।** v1.3.0 से पहले बने vault अपने निर्देश `CLAUDE.md` में रखते हैं, और सभी स्किल उसे पढ़ती रहती हैं। Codex और दूसरे एजेंट भी आपका vault इस्तेमाल कर सकें, इसके लिए प्लगइन अपडेट करें और फिर से कहें **"मेरा सेकंड ब्रेन सेट करो"**। सेटअप *प्रस्ताव* देता है (कभी ज़बरदस्ती नहीं) कि आपकी `CLAUDE.md` को नई `AGENTS.md` में कॉपी किया जाए, `CLAUDE.md` को `@AGENTS.md` ब्रिज के रूप में रखा जाए और `archive/CLAUDE.pre-1.3.0.md` में बैकअप सहेजा जाए।

---

## निजता

सब कुछ आपके कंप्यूटर पर रहता है। Alembra आपका डेटा कहीं नहीं भेजता। सिर्फ़ आपका चुना हुआ मॉडल प्रोवाइडर और आपके चालू किए कनेक्टर (जैसे Gmail या Google Calendar) शामिल होते हैं, और वे वैकल्पिक हैं। आपकी प्रोफ़ाइल vault के छिपे फ़ोल्डर `.auto-memory/` में रहती है।

---

## अक्सर पूछे जाने वाले सवाल

**यह Codex/ChatGPT के साथ चलता है या सिर्फ़ Claude के साथ?** दोनों के साथ, और Cursor, Copilot, Gemini CLI व दूसरे `AGENTS.md`-संगत एजेंट के साथ भी।

**क्या यह मुफ़्त है?** हाँ, MIT लाइसेंस। आप सिर्फ़ उस AI एजेंट का भुगतान करते हैं जो पहले से इस्तेमाल कर रहे हैं।

**क्या Markdown आना ज़रूरी है?** नहीं। एजेंट आपके लिए लिखता है।

**क्या Obsidian के बिना चल सकता है?** हाँ, सिर्फ़ फ़ोल्डर चाहिए, लेकिन Obsidian की ज़ोरदार सिफ़ारिश है।

**क्या यह हिंदी में चलता है?** हाँ। सेटअप में अपनी भाषा बताएँ, एजेंट उसी में लिखेगा। फ़ोल्डरों के नाम पोर्टेबिलिटी के लिए अंग्रेज़ी में रहते हैं।

**मैं पहले से Claude के साथ Alembra इस्तेमाल करता/करती हूँ। क्या अपडेट से मेरा vault टूटेगा?** नहीं। देखें [1.2.x से अपग्रेड करें](#upgrading)।

और सवाल [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ) में।

---

## श्रेय

**सह-लेखक:** [Felipe Venturini](https://github.com/felipe-venturini) और [sioux1to1](https://github.com/sioux1to1)। [Obsidian](https://obsidian.md) समुदाय से प्रेरित और खुले मानकों पर बना: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) और [Agent Plugins](https://agent-plugins.org)।

---

## आगे की योजना

- डेमो वीडियो और Obsidian में vault के स्क्रीनशॉट
- BI विशेषज्ञों के लिए लाइव डेटा (`~~analytics` कनेक्टर)
- और विशेषज्ञ क्षेत्र और अनुवाद: [सुझाव दें](https://github.com/felipe-venturini/alembra/issues/new/choose)

क्या रिलीज़ हो चुका है, यह [खुले issues](https://github.com/felipe-venturini/alembra/issues) और [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) में देखें।

---

## योगदान दें

Alembra ओपन सोर्स (MIT) है। बग और आइडिया → [issue खोलें](https://github.com/felipe-venturini/alembra/issues)। कोड → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md)। अगर Alembra आपके काम आया, तो GitHub पर एक ⭐ दूसरों को इसे ढूँढने में मदद करता है।

🙌 **पहली बार योगदान कर रहे हैं?** [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) या [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) लेबल वाला कोई issue चुनिए। अनुवाद या नया विशेषज्ञ जोड़ना बढ़िया पहला pull request है, और दोनों के लिए कोड लिखने की ज़रूरत नहीं।

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## लाइसेंस

MIT: इस्तेमाल, बदलाव, वितरण और व्यावसायिक उपयोग के लिए मुक्त। देखें [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)।
