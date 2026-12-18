<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — second cerveau IA pour Obsidian (Claude Code, Codex et tout agent AGENTS.md)

**Transformez votre agent IA en second cerveau proactif : comptes rendus de réunion, tâches, briefings quotidiens et décisions, enregistrés en Markdown simple dans votre propre coffre Obsidian.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 Disponible en: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **Documentation et guides** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **Site web** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ s'appelle désormais Alembra.** Le même plugin sous un nouveau nom (v2.0.0). Vous utilisez déjà Mind++ ? Votre coffre ne change pas et l'installation migre toute seule ; voir [Passer de Mind++ à Alembra](#alembra-2).

**Alembra est un plugin gratuit et open source de second cerveau IA pour Obsidian.** Il fonctionne avec [Claude](https://claude.ai/download) (application de bureau et Claude Code), avec [OpenAI Codex](https://developers.openai.com/codex) et avec tout agent qui lit [`AGENTS.md`](https://agents.md) et les [Agent Skills](https://agentskills.io) : Cursor, GitHub Copilot, Gemini CLI et d'autres. Il transforme les réunions en notes structurées, suit vos engagements par client et par projet, vous donne un briefing chaque matin et une revue chaque semaine, enregistre les décisions sous forme d'ADR et transmet les questions métier à 68 spécialistes en lecture seule. Tout reste en Markdown dans un coffre [Obsidian](https://obsidian.md) qui vous appartient : pas de base de données, pas de dépendance à un fournisseur, et le plugin n'envoie vos données nulle part.

**Télécharger → [dernière version](https://github.com/felipe-venturini/alembra/releases/latest)** · **Installer pour → [Répertoire de plugins Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [autres agents](#other-agents)**

| **2 800+** | **100+** | **0** | **600 000+** |
|:---:|:---:|:---:|:---:|
| installations | organisations | désinstallation à ce jour | chargements, zéro erreur |

<sub>Claude plugin analytics, du 20 sept. au 16 déc. 2026.</sub>

---

## Jamais utilisé ce genre d'outil ? Commencez ici.

**Obsidian** est une application gratuite ([obsidian.md](https://obsidian.md)) qui lit un dossier de fichiers texte `.md` (Markdown) sur votre ordinateur et l'affiche comme un joli carnet relié. Comme tout est en texte simple, **vos notes vous appartiennent pour toujours** : pas d'abonnement, pas de fournisseur qui peut disparaître.

**Un agent IA** (Claude via [claude.ai/download](https://claude.ai/download) ou la ligne de commande `claude`, Codex via l'application de bureau ChatGPT ou la ligne de commande `codex`, ou un autre) peut lire et écrire des fichiers sur votre ordinateur. Une fois Alembra installé, l'agent apprend une façon précise d'organiser vos notes dans ce dossier : quand vous dites « j'ai eu une réunion avec Jean », il rédige le compte rendu, extrait les tâches et met à jour votre liste.

**Pas besoin d'être développeur.** Pas besoin de connaître Git ni YAML. Alembra gère la structure ; vous parlez simplement à votre agent.

> 💡 **C'est quoi, le « terminal » ?** C'est l'application où l'on tape des commandes : **Terminal** sur macOS, **PowerShell** sur Windows. Quand vous voyez un bloc de code, copiez-le, collez-le dans le terminal et appuyez sur Entrée. Si vous n'utilisez que les applications de bureau (Claude ou ChatGPT), vous en aurez à peine besoin.

---

## Pourquoi Alembra ?

- **Aucune dépendance à un fournisseur** : vos données sont des fichiers `.md` lisibles dans n'importe quel éditeur
- **Aucune dépendance à un modèle** : le même coffre fonctionne avec Claude, Codex et tout agent compatible `AGENTS.md`
- **Confidentialité par défaut** : tout reste dans votre dossier, sur votre ordinateur
- **Natif Obsidian** : propriétés typées, vues **Bases** prêtes à l'emploi (réunions, décisions, idées, par client), modèles et tâches au format **Tasks/Dataview**
- **L'IA traite, vous validez** : rien n'est déplacé ni supprimé sans votre accord
- **Proactif** : signale les tâches en retard et les clients sans contact sans qu'on le demande
- **Multilingue** : fonctionne dans la langue dans laquelle vous écrivez

---

## Compatible avec

| Hôte | Fonctionnement | Installation |
|------|------|------|
| **Claude desktop** | Plugin (13 skills + 68 sous-agents) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | Plugin via marketplace (skills + sous-agents) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Plugin via marketplace (skills) + 68 agents Codex natifs | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

Le coffre est configuré par un fichier **`AGENTS.md`**, le standard ouvert lu par la plupart des agents, plus un `CLAUDE.md` d'une ligne qui l'importe pour que Claude charge les mêmes instructions.

---

## Voyez-le en action

Vous collez une transcription (ou dites simplement *« j'ai eu une réunion avec ACME sur le lancement du T1 : budget approuvé, Ana envoie le plan révisé vendredi »*). Alembra écrit trois choses :

**1. Le compte rendu de réunion** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. La liste de tâches** — `Tasks ACME.md` reçoit `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, au format compris par le plugin Obsidian **Tasks**.

**3. Le tableau de bord du client** — `ACME.md` reçoit *Dernière réunion : [[2026-12-17 Q1 launch kickoff]]*, et sa table **Bases** intégrée liste toutes les réunions et décisions d'ACME.

Le lendemain matin, *« brief »* affiche l'agenda, ce qui est en retard, et le fait que le plan d'Ana est attendu vendredi.

---

## Démarrage rapide en 5 minutes

### 1. Installez les outils

| Outil | Rôle | Link |
|------|------|------|
| **Un agent IA (obligatoire)** | Exécute le plugin ; choisissez-en un | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | Navigateur visuel de vos notes (fortement recommandé) | [obsidian.md](https://obsidian.md) |
| **Synchronisation (facultatif)** | Sauvegarde et accès partout : [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive ou Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. Choisissez où vivra votre coffre

Choisissez un dossier sur votre ordinateur. Toutes vos notes, réunions et décisions y seront enregistrées.

- **Le plus simple** : créez un dossier comme `~/Documents/Alembra`
- **Avec sauvegarde cloud automatique** : créez-le dans un dossier synchronisé (`~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` ou iCloud Drive)
- **Utilisateur avancé** : utilisez [Obsidian Git](https://github.com/Vinzent03/obsidian-git) pour versionner le coffre dans un dépôt GitHub privé

### 3. Installez le plugin Alembra

<a id="claude-desktop-app"></a>
#### Application de bureau Claude

**Recommandé — depuis le répertoire officiel de plugins Claude :** ouvrez **[Alembra dans le répertoire de plugins Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** et cliquez sur **Installer**. Les mises à jour arrivent automatiquement.

**Option 1 : depuis le fichier**

1. Téléchargez le fichier [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Ouvrez Claude → **Réglages** → **Plugins**
3. Glissez le fichier `.plugin` dans le panneau (ou cliquez sur **Installer depuis un fichier**)

**Option 2 : depuis le marketplace (reçoit les mises à jour) :** dans Claude → **Réglages** → **Plugins**, ajoutez un marketplace avec l'URL `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Dans Claude Code (v2.1.275+), en une étape :

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

Ou depuis le terminal :

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Redémarrez Claude Code (`/quit` puis rouvrez-le).

<a id="codex"></a>
#### Codex (CLI)

Collez dans le terminal :

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

Ou, après avoir ajouté le marketplace, installez-le avec `/plugins` dans Codex.

**Application de bureau Codex (ChatGPT / Codex) :** l'application partage la configuration des plugins (`~/.codex`) avec la ligne de commande. Lancez une fois les deux commandes ci-dessus dans le terminal, redémarrez l'application et Alembra apparaît dans **Plugins**. Utilisez les skills en langage naturel ou avec une mention `@alembra`.

<a id="codex-agents"></a>
##### Installez les 68 agents spécialistes dans Codex (recommandé)

Les plugins Codex installent des skills mais pas d'agents ; Alembra fournit donc ses agents au format natif de Codex dans [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents). Choisissez une méthode :

- **Automatique :** dans votre coffre, dites à Codex **« configure mon second cerveau »** et acceptez l'offre d'installer les agents. Le setup les copie dans `.codex/agents/` du coffre.
- **Manuel, pour ce coffre uniquement** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Manuel, pour tous les projets :** copiez les mêmes fichiers dans `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

Pas de cache du plugin ? Lancez `git clone https://github.com/felipe-venturini/alembra.git` et copiez depuis `alembra/integrations/codex/agents/`. Redémarrez Codex et demandez *« quels agents Alembra peux-tu utiliser ? »* : vous devriez voir des noms comme `vault-researcher`. Sans ces fichiers, Alembra fonctionne quand même dans Codex avec des sous-agents génériques.

<a id="other-agents"></a>
#### Gemini CLI

Alembra est une [extension Gemini CLI](https://geminicli.com/docs/extensions/) (elle figure aussi dans la [galerie d’extensions](https://geminicli.com/extensions/)). Dans le terminal (hors d’une session Gemini) :

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

Acceptez l’invite, puis lancez Gemini CLI depuis le dossier de votre vault (`cd ~/Documents/Alembra && gemini`). Vérifiez avec `/extensions list` (vous devez voir **alembra** avec 13 skills) et dites **« set up my second brain »**.

- **Mettre à jour :** `gemini extensions update alembra` (ou installez avec `--auto-update`).
- **Contenu :** les 13 skills, un fichier de contexte qui demande à Gemini de lire l’`AGENTS.md` du vault, et les 68 spécialistes comme sous-agents en lecture seule.
- **Instructions du vault :** par défaut, Gemini CLI lit `GEMINI.md`, pas `AGENTS.md`. Le setup propose de créer un `GEMINI.md` d’une ligne (`@AGENTS.md`).
- **Désinstaller :** `gemini extensions uninstall alembra`. Vos notes ne sont pas touchées.

#### Cursor, Copilot, Gemini CLI et autres agents

Tout agent compatible [Agent Skills](https://agentskills.io) utilise directement les skills de Alembra :

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

Consultez la documentation de votre agent pour connaître son dossier de skills.

### 4. Ouvrez votre agent dans le dossier du coffre

- **Applications de bureau (Claude, ChatGPT/Codex) :** choisissez le dossier de l'étape 2 comme dossier de projet.
- **Ligne de commande (`claude`, `codex`) :** placez-vous dans le dossier (`cd ~/Documents/Alembra`) et lancez `claude` ou `codex` depuis là.

### 5. Lancez le setup

Dites à votre agent :

> **"configure mon second cerveau"**

Le setup vous interroge sur votre contexte (clients, produits, outils), crée les dossiers, écrit un **`AGENTS.md`** personnalisé (plus le pont `CLAUDE.md`), crée des vues Obsidian Bases et des modèles, et propose de programmer le briefing quotidien et la revue hebdomadaire.

### 6. Commencez à l'utiliser

- Dites **« brief »** chaque matin → agenda du jour, tâches en retard et relances
- Dites **« j'ai eu une réunion avec X »** après chaque appel → l'agent rédige le compte rendu et met à jour vos tâches
- Dites **« weekly review »** chaque vendredi → l'agent fait le bilan de la semaine

---

## Ce que contient le plugin

### 13 skills

Les skills suivent le format ouvert [Agent Skills](https://agentskills.io) et fonctionnent sur tous les hôtes ci-dessus.

| Skill | Rôle | Exemple |
|------|------|------|
| `setup-alembra` | Crée votre coffre de zéro (ou met à jour un coffre existant) | « configure mon second cerveau » |
| `user-profile` | Enregistre votre profil professionnel et personnel | « mets à jour mon profil » |
| `new-meeting` | Transforme transcriptions ou notes en comptes rendus avec tâches | « j'ai eu une réunion avec X » |
| `meeting-prep` | Prépare une réunion : derniers comptes rendus, tâches, sujets | « prépare la réunion avec X » |
| `capture-idea` | Capture rapide d'idées, classées automatiquement | « note ça : … » |
| `new-decision` | Enregistre une décision (ADR) | « enregistre une décision » |
| `knowledge-search` | Recherche dans le coffre avec synthèse et sources | « que sais-je sur X ? » |
| `stakeholder-update` | Point d'avancement pour un client ou un projet | « statut de X » |
| `daily-brief` | Briefing du matin : agenda, retards, relances | « brief » |
| `weekly-review` | Bilan du vendredi : fait, à risque, à venir | « weekly review » |
| `process-inbox` | Range les fichiers sans destination, avec confirmation | « traite l'inbox » |
| `process-meeting-emails` | E-mails Gemini / Fireflies / Otter → comptes rendus | « traite les e-mails de réunion » |
| `specialist` | Envoie la question à des spécialistes, avec un juge qui arbitre | « /specialist marketing … » |

### 68 agents

Les agents sont des sous-processus autonomes en lecture seule. Claude Code les exécute comme sous-agents natifs ; dans Codex ils s'installent comme agents natifs (voir plus haut) ; sur les autres hôtes, les skills `specialist` et `knowledge-search` les exécutent comme sous-agents génériques ou dans la conversation.

| Agent | Rôle | Quand |
|------|------|------|
| `vault-researcher` | Lit beaucoup de fichiers sans encombrer la conversation | Quand `knowledge-search` trouve plus de 15 fichiers |
| `vault-auditor` | Bilan de santé du coffre | À la demande ou chaque semaine |
| `specialist-judge` | Arbitre : choisit les spécialistes et concilie leurs rapports | Via `specialist` |
| `marketing-*` | BI, médias, SEO, réseaux sociaux, planning stratégique, comptes, création, production, opérations | `specialist marketing` |
| `tech-*` | Ingénierie et infrastructure | `specialist tech` |
| `finance-*` | Contrôle de gestion et opérations financières | `specialist finance` |
| `hr-*` | RH : DRH, business partner, recrutement, formation, culture | `specialist hr` |
| `dp-*` | Administration du personnel : paie, avantages | `specialist dp` |
| `legal-*` | Conseil juridique et conformité (DPO/RGPD-LGPD) | `specialist legal` |
| `admin-*` | Administration et services généraux | `specialist admin` |

### Tâches programmées

Le setup propose de les programmer avec le planificateur de votre hôte ou avec une ligne cron prête à l'emploi (`claude -p` / `codex exec`) :

| Tâche | Quand | Skill |
|------|------|------|
| Daily brief | 8 h, jours ouvrés | `daily-brief` |
| Weekly review | 17 h, vendredi | `weekly-review` |
| E-mails de réunion | Toutes les 2 heures | `process-meeting-emails` |
| Audit du coffre | 9 h, lundi | `vault-auditor` |

---

## Organisation de votre coffre

Alembra crée et maintient cette structure ; votre agent sait où va chaque chose.

```
AGENTS.md               ← instructions du coffre, lues par tout agent
CLAUDE.md               ← pont d'une ligne (@AGENTS.md) pour Claude
clients/{client}/       ← un dossier par client
  {Client}.md           ← tableau de bord : contacts, projets, statut (+ vue Bases)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← documents de référence
  Tasks {Client}.md     ← tâches ouvertes
products/               ← vos produits (le cas échéant)
operational/            ← travail interne, configuration
personal/               ← projets et objectifs personnels
shared/                 ← modèles, vues Bases (.base), pièces jointes
inbox/                  ← éléments sans destination
archive/                ← éléments clos : déplacés ici, jamais supprimés
```

> 💡 **Dans Obsidian :** ouvrez `shared/bases/Meetings.base` pour voir toutes les réunions sous forme de tableau. Installez le plugin communautaire **Tasks** pour que les dates `📅` des tâches servent de filtres et de rappels.

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Passer de Mind++ (1.x) à Alembra 2.0

Mind++ a été renommé **Alembra** dans la v2.0.0. C'est le même plugin, avec les mêmes skills, agents et format de coffre. **Vos notes n'ont besoin d'aucun changement.** Un dossier `Mind++`, le titre `# Mind++ — vault instructions` ou des tâches planifiées `mind-plus-plus-*` continuent de fonctionner.

- **Claude Code et app Claude (via le marketplace) :** le marketplace indique que `mind-plus-plus` est devenu `alembra`, et l'installation comme les réglages migrent tout seuls à la prochaine mise à jour. Pour l'anticiper : `claude plugin marketplace update felipe-venturini`, puis `/reload-plugins` ou redémarrez.
- **App Claude (fichier `.plugin`) :** installez [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) puis supprimez Mind++ pour que les skills n'apparaissent pas en double.
- **Codex :** `mind-plus-plus@felipe-venturini` reste en 1.3.0, car Codex ne suit pas les renommages : il continue de fonctionner, mais sans nouvelles mises à jour. Pour passer à la 2.0 et au-delà : `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`.
- **Autres agents (git clone) :** le dépôt est devenu `felipe-venturini/alembra` et GitHub redirige l'ancienne adresse. `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- Les commandes avec namespace changent : `/alembra:daily-brief` au lieu de `/mind-plus-plus:daily-brief`. Les demandes en langage naturel restent identiques. La skill d'installation s'appelle désormais `setup-alembra` ; `setup-mind-plus-plus` reste un alias pendant la 2.x.
- Vous voyez `Plugin "mind-plus-plus" not found in marketplace` ? Votre Claude Code est antérieur à la prise en charge des renommages : mettez-le à jour, ou lancez `claude plugin uninstall mind-plus-plus@felipe-venturini` puis `claude plugin install alembra@felipe-venturini`.

---

## Mettre à jour depuis 1.2.x (CLAUDE.md → AGENTS.md)

**Rien ne casse.** Les coffres créés avant la v1.3.0 gardent leurs instructions dans `CLAUDE.md`, et toutes les skills continuent de le lire. Pour que Codex et les autres agents utilisent aussi votre coffre, mettez le plugin à jour et dites de nouveau **« configure mon second cerveau »**. Le setup *propose* (sans jamais imposer) de copier votre `CLAUDE.md` vers un nouveau `AGENTS.md`, de garder `CLAUDE.md` comme pont `@AGENTS.md` et d'enregistrer une copie dans `archive/CLAUDE.pre-1.3.0.md`.

---

## Confidentialité

Tout reste sur votre ordinateur. Alembra n'envoie vos données nulle part. Seuls interviennent le fournisseur de modèle que vous avez choisi et les connecteurs que vous activez (par exemple Gmail ou Google Agenda), qui sont facultatifs. Votre profil se trouve dans le dossier caché `.auto-memory/` du coffre.

---

## Questions fréquentes

**Ça marche avec Codex/ChatGPT ou seulement avec Claude ?** Avec les deux, et avec Cursor, Copilot, Gemini CLI et d'autres agents compatibles `AGENTS.md`.

**C'est gratuit ?** Oui, licence MIT. Vous payez seulement l'agent IA que vous utilisez déjà.

**Faut-il connaître le Markdown ?** Non. L'agent l'écrit pour vous.

**Puis-je l'utiliser sans Obsidian ?** Oui, il suffit du dossier, mais Obsidian est fortement recommandé.

**Ça marche en français ?** Oui. Indiquez votre langue pendant le setup et l'agent écrira dans cette langue. Les dossiers restent en anglais pour la portabilité.

**J'utilise déjà Alembra avec Claude. La mise à jour casse-t-elle mon coffre ?** Non. Voir [Mettre à jour depuis 1.2.x](#upgrading).

D'autres questions dans le [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

---

## Crédits

**Co-auteurs :** [Felipe Venturini](https://github.com/felipe-venturini) et [sioux1to1](https://github.com/sioux1to1). Inspiré par la communauté [Obsidian](https://obsidian.md) et fondé sur des standards ouverts : [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) et [Agent Plugins](https://agent-plugins.org).

---

## Feuille de route

- Vidéo de démonstration et captures du coffre dans Obsidian
- Données en direct pour les spécialistes BI (connecteurs `~~analytics`)
- Plus de domaines de spécialistes et de traductions : [proposez-en un](https://github.com/felipe-venturini/alembra/issues/new/choose)

Consultez les [issues ouvertes](https://github.com/felipe-venturini/alembra/issues) et le [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) pour voir ce qui est déjà sorti.

---

## Contribuer

Alembra est open source (MIT). Bugs et idées → [ouvrez une issue](https://github.com/felipe-venturini/alembra/issues). Code → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md). Si Alembra vous est utile, une ⭐ sur GitHub aide d'autres personnes à le trouver.

🙌 **Première contribution ?** Choisissez une issue étiquetée [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) ou [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). Une traduction ou un nouveau spécialiste font une excellente première pull request, sans écrire de code.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## Licence

MIT : libre d'utiliser, modifier, distribuer et commercialiser. Voir [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE).
