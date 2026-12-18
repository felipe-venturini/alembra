<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — segundo cérebro com IA para Obsidian (Claude Code, Codex e qualquer agente AGENTS.md)

**Transforme seu agente de IA em um segundo cérebro proativo: atas de reunião, tarefas, briefs diários e decisões — tudo em Markdown puro, no seu próprio vault do Obsidian.**

[![Última release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![Licença: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Funciona com Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Funciona com Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compat%C3%ADvel-4f46e5)](https://agents.md)

> 🌍 Disponível em: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **Docs completas e guias** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **Site** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **O Mind++ agora se chama Alembra.** Mesmo plugin, nome novo (v2.0.0). Já usa o Mind++? Seu vault não precisa de mudança e a instalação migra sozinha; veja [Atualizando do Mind++](#alembra-2).

**Alembra é um plugin gratuito e open-source de segundo cérebro com IA para o Obsidian.** Funciona com o [Claude](https://claude.ai/download) (app desktop e Claude Code), com o [OpenAI Codex](https://developers.openai.com/codex) e com qualquer agente que leia [`AGENTS.md`](https://agents.md) e [Agent Skills](https://agentskills.io) — Cursor, GitHub Copilot, Gemini CLI e outros. Ele transforma reuniões em atas estruturadas, acompanha compromissos por cliente e projeto, entrega um brief matinal e uma revisão semanal, registra decisões como ADRs e encaminha perguntas de negócio para 68 especialistas de domínio (somente leitura). Tudo fica em Markdown puro, em um vault do [Obsidian](https://obsidian.md) que é seu — sem banco de dados, sem lock-in e sem o plugin enviar seus dados para lugar nenhum.

**Baixar → [release mais recente](https://github.com/felipe-venturini/alembra/releases/latest)** · **Instalar no → [Diretório de plugins do Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#app-desktop-do-claude) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [outros agentes](#cursor-copilot-gemini-cli-e-outros-agentes)**

| **2.800+** | **100+** | **0** | **600.000+** |
|:---:|:---:|:---:|:---:|
| instalações | organizações | desinstalações até agora | carregamentos, zero erros |

<sub>Dados do Claude plugin analytics, de 20 de set. a 16 de dez. de 2026.</sub>

---

## Nunca usou isso antes? Comece por aqui.

Se você nunca ouviu falar em Obsidian ou escreveu uma nota em Markdown, sem problema. Em um parágrafo:

**Obsidian** é um app gratuito ([obsidian.md](https://obsidian.md)) que lê uma pasta de arquivos `.md` (Markdown, texto puro) no seu computador e mostra como um caderno bonito e interconectado. Como tudo é texto simples, **suas notas são suas para sempre** — sem lock-in de nuvem, sem assinatura paga, sem fornecedor que pode desaparecer.

**Um agente de IA** — o Claude ([claude.ai/download](https://claude.ai/download) ou o CLI `claude`), o Codex (app desktop do ChatGPT ou o CLI `codex`) ou outro agente — consegue ler e escrever arquivos na sua máquina. Quando você instala o Alembra, o agente aprende um jeito específico de organizar suas notas nessa pasta. Assim, quando você diz "tive uma reunião com o João", ele escreve a ata, extrai os próximos passos e atualiza sua lista de pendências automaticamente.

**Você não precisa ser desenvolvedor.** Não precisa saber Git nem YAML. O Alembra cuida da estrutura; você só conversa com o seu agente.

> 💡 **O que é o "terminal"?** É o app onde se digitam comandos: **Terminal** no macOS, **PowerShell** no Windows. Quando aparecer um bloco de código abaixo, copie, cole no terminal e aperte Enter. Se você usa só os apps desktop (Claude ou ChatGPT), quase não vai precisar dele.

---

## Por que Alembra?

- **Sem lock-in de dados** — seus dados são arquivos `.md` puros, legíveis em qualquer editor
- **Sem lock-in de modelo** — o mesmo vault funciona com Claude, Codex e qualquer agente compatível com `AGENTS.md`; troque de ferramenta sem migrar notas
- **Privacidade por padrão** — tudo fica na sua pasta, no seu computador
- **Nativo no Obsidian** — properties tipadas, views prontas do **Bases** (reuniões, decisões, ideias, por cliente), templates e tarefas no formato do **Tasks/Dataview**; graph view e backlinks funcionam de fábrica
- **IA processa, humano confirma** — nada é movido ou apagado sem a sua aprovação
- **Proativo, não reativo** — traz à tona tarefas vencidas e clientes sem contato sem você perguntar
- **Multilíngue** — funciona no idioma em que você escreve

---

## Funciona com

| Host | Como o Alembra roda | Instalação |
|------|--------------------|------------|
| **App desktop do Claude** | Plugin (skills + 68 subagentes) | [arquivo `.plugin`](#app-desktop-do-claude) |
| **Claude Code** (CLI, IDE, web) | Plugin via marketplace (skills + subagentes) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Plugin via marketplace (skills) + 68 agentes nativos do Codex instalados pelo setup | [`codex plugin marketplace add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI e outros** | Agent Skills + `AGENTS.md` | [copiar `plugins/alembra/skills/`](#cursor-copilot-gemini-cli-e-outros-agentes) |

O vault é configurado com um arquivo **`AGENTS.md`** — o padrão aberto que a maioria dos agentes lê — mais um `CLAUDE.md` de uma linha que o importa, para que todo produto Claude carregue as mesmas instruções.

---

## Veja funcionando

Você cola uma transcrição (ou só diz *"tive uma reunião com a ACME sobre o lançamento do Q1: aprovaram o orçamento e a Ana manda o plano revisado até sexta"*). O Alembra escreve três coisas:

**1. A ata da reunião** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. A lista de tarefas** — `Tasks ACME.md` recebe `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, no formato que o plugin **Tasks** do Obsidian entende.

**3. O painel do cliente** — `ACME.md` recebe *Última reunião: [[2026-12-17 Q1 launch kickoff]]*, e a tabela **Bases** embutida lista todas as reuniões e decisões da ACME.

Na manhã seguinte, *"brief"* mostra a agenda, o que está atrasado e que o plano da Ana vence na sexta.

---

## Início rápido em 5 minutos

> 👉 **Prefere um passo a passo detalhado?** → [Guia de Instalação no Wiki](https://github.com/felipe-venturini/alembra/wiki/Installation-Guide)

### 1. Instale as ferramentas

| Ferramenta | O que faz | Link |
|------------|-----------|------|
| **Um agente de IA** (obrigatório) | Roda o plugin — escolha um | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** (fortemente recomendado) | Navegador visual das suas notas | [obsidian.md](https://obsidian.md) |
| **Sua opção de sync** (opcional) | Backup e acesso em qualquer lugar — [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud Drive, OneDrive ou Dropbox | veja [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. Escolha onde o vault vai morar

- **Mais simples** — crie uma pasta tipo `~/Documents/Alembra`
- **Com backup automático na nuvem** — crie a pasta dentro de um local sincronizado: `~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` ou `~/Library/Mobile Documents/com~apple~CloudDocs/Alembra` (iCloud)
- **Usuário avançado** — use o [plugin Obsidian Git](https://github.com/Vinzent03/obsidian-git) para versionar o vault em um repo privado no GitHub (histórico, rollback e sync no celular pelo app do Obsidian)

### 3. Instale o plugin Alembra

#### App desktop do Claude

**Recomendado — pelo diretório oficial de plugins do Claude:** abra o **[Alembra no diretório de plugins do Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** e clique em **Instalar**. As atualizações chegam sozinhas.

**Opção 1, pelo arquivo:**

1. Baixe o arquivo [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) mais recente
2. Abra o Claude → **Configurações** → **Plugins**
3. Arraste o arquivo `.plugin` para o painel (ou clique em **Instalar a partir de arquivo**)

**Opção 2, pelo marketplace (recebe atualizações):** no Claude → **Configurações** → **Plugins**, adicione um marketplace com a URL `https://github.com/felipe-venturini/alembra` e instale o **alembra**.

#### Claude Code (CLI)

Dentro do Claude Code (v2.1.275+), em um passo:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

Ou pelo terminal:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Reinicie o Claude Code (`/quit`, depois reabra).

#### Codex

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

Ou, depois de adicionar o marketplace, instale pelo `/plugins` no Codex CLI.

**App desktop do Codex (ChatGPT / Codex):** o app compartilha as configurações de plugins (`~/.codex`) com o CLI. Rode os dois comandos acima uma vez no terminal, reinicie o app e o Alembra aparece em **Plugins**. Sem o CLI, adicione o marketplace `felipe-venturini/alembra` pela tela **Plugins** do app. Chame as skills em linguagem natural ("configurar meu segundo cérebro") ou com uma menção `@alembra`.

##### Instale os 68 agentes especialistas no Codex (recomendado)

Os plugins do Codex instalam skills, mas não agentes. Por isso o Alembra traz os agentes no formato nativo do Codex em [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents). Escolha um caminho:

- **Automático:** dentro do vault, diga ao Codex **"configurar meu segundo cérebro"** (vale também para um vault que já existe) e aceite a oferta de instalar os agentes. O setup copia os arquivos para o `.codex/agents/` do vault.
- **Manual, só neste vault** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra            # a pasta do seu vault
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Manual, para todos os projetos** (global): copie os mesmos arquivos para `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

Sem o cache do plugin (por exemplo, se você usa só as skills)? Rode `git clone https://github.com/felipe-venturini/alembra.git` e copie de `alembra/integrations/codex/agents/`. Reinicie o Codex e confira perguntando *"quais agentes do Alembra você consegue acionar?"*. Devem aparecer nomes como `vault-researcher` e `marketing-bi-insights`. Depois de atualizar o plugin, repita a cópia (ou rode o setup de novo). Sem esses arquivos o Alembra continua funcionando no Codex, porque as skills usam subagentes genéricos.

#### Gemini CLI

O Alembra é uma [extensão do Gemini CLI](https://geminicli.com/docs/extensions/) (também aparece na [galeria de extensões](https://geminicli.com/extensions/)). No terminal (fora de uma sessão do Gemini):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

Confirme o aviso e abra o Gemini CLI na pasta do seu vault (`cd ~/Documents/Alembra && gemini`). Confira com `/extensions list` (deve aparecer **alembra** com 13 skills) e diga **"configure meu segundo cérebro"**.

- **Atualizar:** `gemini extensions update alembra` (ou instale com `--auto-update`).
- **O que vem junto:** as 13 skills, um arquivo de contexto que manda o Gemini ler o `AGENTS.md` do vault e os 68 especialistas como sub-agentes somente leitura.
- **Instruções do vault:** por padrão o Gemini CLI lê `GEMINI.md`, não `AGENTS.md`. O setup oferece criar um `GEMINI.md` de uma linha (`@AGENTS.md`).
- **Desinstalar:** `gemini extensions uninstall alembra`. Suas notas não são tocadas.

#### Cursor, Copilot, Gemini CLI e outros agentes

Qualquer agente compatível com [Agent Skills](https://agentskills.io) usa as skills do Alembra diretamente:

```bash
git clone https://github.com/felipe-venturini/alembra.git
# copie (ou crie um symlink) das skills para a pasta de skills do seu agente, por exemplo:
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

### 4. Aponte o agente para a pasta do vault

- **Apps desktop (Claude, ChatGPT/Codex):** selecione a pasta do passo 2 como pasta de projeto/workspace.
- **CLIs (`claude`, `codex`, …):** abra o agente de dentro da pasta do vault — ele usa o diretório atual como raiz do projeto.

### 5. Rode o setup

Diga ao seu agente:

> **"configurar meu segundo cérebro"**

O setup pergunta sobre seu contexto (clientes, produtos, ferramentas), cria a estrutura de pastas, escreve um **`AGENTS.md`** personalizado (mais a ponte `CLAUDE.md`) e oferece agendar o daily brief e a weekly review.

### 6. Comece a usar

- Diga **"brief"** toda manhã → agenda do dia, tarefas vencidas e follow-ups
- Diga **"tive uma reunião com X"** depois de cada call → o agente escreve a ata e atualiza suas tarefas
- Diga **"weekly review"** toda sexta → o agente consolida a semana

---

## O que vem dentro do plugin

### 13 skills

As skills seguem o formato aberto [Agent Skills](https://agentskills.io) (`plugins/alembra/skills/<nome>/SKILL.md`) e funcionam em todos os hosts acima.

| Skill | O que faz | Exemplo de gatilho |
|-------|-----------|--------------------|
| `setup-alembra` | Cria o vault do zero (ou atualiza um existente) | "configurar meu segundo cérebro" |
| `user-profile` | Captura seu perfil profissional e pessoal | "atualizar meu perfil" |
| `new-meeting` | Transforma transcrições ou notas em atas com próximos passos | "tive uma reunião com X" |
| `meeting-prep` | Briefing pré-reunião — últimas atas, tarefas abertas, pautas | "prep para reunião com X" |
| `capture-idea` | Captura rápida de ideia, auto-classificada | "anota isso: …" |
| `new-decision` | Registra um ADR (Architecture Decision Record) no escopo certo | "registrar decisão" |
| `knowledge-search` | Busca no vault com síntese e links das fontes | "o que eu sei sobre X" |
| `stakeholder-update` | Status report externo para cliente, produto ou projeto | "update do cliente X" |
| `daily-brief` | Brief matinal: agenda, tarefas vencidas, follow-ups | "brief" |
| `weekly-review` | Consolidação de sexta: feito, em risco, próximo | "weekly review" |
| `process-inbox` | Triagem de arquivos sem destino, com confirmação | "processar inbox" |
| `process-meeting-emails` | Pipeline: emails do Gemini / Fireflies / Otter → atas estruturadas | "pipeline de reuniões" |
| `specialist` | Encaminha o pedido ao juiz universal, que escolhe especialistas, arbitra os relatórios e propõe um entregável | "/specialist marketing …" |

### 68 agentes

Agentes são subprocessos autônomos e somente leitura, que rodam isolados e devolvem um resultado limpo. No Claude Code eles rodam como subagentes nativos. No Codex, cada agente também vem como agente nativo do Codex (`integrations/codex/agents/`), que o setup instala no `.codex/agents/` do vault. Nos demais hosts as skills `specialist` e `knowledge-search` usam as mesmas definições via **despacho portátil** — como subagentes genéricos, ou inline quando o host não tem subagentes.

| Agente | O que faz | Quando roda |
|--------|-----------|-------------|
| `vault-researcher` | Leitura profunda de muitos arquivos sem poluir a conversa | Quando `knowledge-search` encontra >15 arquivos |
| `vault-auditor` | Health check: tarefas vencidas, clientes silenciosos, arquivos órfãos | Sob demanda ("audita meu vault") ou semanal |
| `specialist-judge` | Árbitro universal: triagem, reconciliação e decisões sobre dúvidas | Via `specialist` |
| `marketing-*` | BI, mídia, SEO, social, planejamento, atendimento, criação, produção, operações | `specialist marketing` |
| `tech-*` | Engenharia (CTO, front/back, CRM, QA) e infraestrutura | `specialist tech` |
| `finance-*` | Controladoria (CFO, controller) e operações (pagar, receber, tesouraria) | `specialist finance` |
| `hr-*` | Pessoas: CHRO, business partner, recrutamento, treinamento, cultura | `specialist hr` |
| `dp-*` | Departamento Pessoal: coordenação, folha, benefícios, assistente | `specialist dp` |
| `legal-*` | Jurídico consultivo (geral, societário, trabalhista, PI) e compliance (DPO/LGPD) | `specialist legal` |
| `admin-*` | Administrativo e facilities | `specialist admin` |

### Tarefas agendadas

O setup oferece agendar estas tarefas usando o agendador do seu host (tarefas agendadas do Claude, automações do Codex, …) ou uma linha de cron pronta para o modo headless (`claude -p` / `codex exec`):

| Tarefa | Horário padrão | Skill |
|--------|----------------|-------|
| Daily brief | 8:00, dias úteis | `daily-brief` |
| Weekly review | 17:00, sexta | `weekly-review` |
| Pipeline de emails | A cada 2 horas | `process-meeting-emails` |
| Auditoria do vault | 9:00, segunda | agente `vault-auditor` |

---

## Como seu vault fica organizado

```
AGENTS.md               ← instruções do vault, lidas por qualquer agente de IA
CLAUDE.md               ← ponte de uma linha (@AGENTS.md) para o Claude
clients/{cliente}/      ← uma pasta por cliente
  {Cliente}.md          ← dashboard com contatos, projetos ativos, status
  meetings/             ← YYYY-MM-DD Título.md
  decisions/            ← ADRs — NNN Título.md
  references/           ← briefings, planilhas, docs de apoio
  Tasks {Cliente}.md    ← lista de pendências

products/{produto}/     ← seus próprios produtos (se tiver)
operational/            ← trabalho interno, equipe, config
personal/               ← projetos pessoais, metas, notas
shared/                 ← templates, views do Bases (.base), prompts, anexos
inbox/                  ← itens sem destino — triagem com process-inbox
archive/                ← itens encerrados — movidos para cá, nunca deletados
```

---

<a id="alembra-2"></a>

## Atualizando do Mind++ (1.x) para o Alembra 2.0

O Mind++ passou a se chamar **Alembra** na v2.0.0. É o mesmo plugin, com as mesmas skills, agentes e formato de vault. **Suas notas não precisam de nenhuma mudança.** Uma pasta `Mind++`, o título `# Mind++ — vault instructions` ou tarefas agendadas `mind-plus-plus-*` continuam funcionando.

- **Claude Code e app do Claude (pelo marketplace):** o marketplace avisa que `mind-plus-plus` agora é `alembra`, e a instalação e as configurações migram sozinhas na próxima atualização. Para adiantar: `claude plugin marketplace update felipe-venturini`, depois `/reload-plugins` ou reinicie.
- **App do Claude (arquivo `.plugin`):** instale o [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) e remova o Mind++ para as skills não aparecerem duas vezes.
- **Codex:** `mind-plus-plus@felipe-venturini` fica na 1.3.0, porque o Codex não acompanha renomeações: continua funcionando, mas sem novas atualizações. Para receber a 2.0 em diante: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`.
- **Outros agentes (git clone):** o repositório mudou para `felipe-venturini/alembra` e o GitHub redireciona o endereço antigo. `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- Comandos com namespace mudam: `/alembra:daily-brief` em vez de `/mind-plus-plus:daily-brief`. Pedidos em linguagem natural continuam iguais. A skill de setup agora é `setup-alembra`; `setup-mind-plus-plus` segue como alias na 2.x.
- Apareceu `Plugin "mind-plus-plus" not found in marketplace`? Seu Claude Code é anterior ao suporte a renomeação: atualize-o, ou rode `claude plugin uninstall mind-plus-plus@felipe-venturini` e `claude plugin install alembra@felipe-venturini`.

---

## Atualizando da 1.2.x (CLAUDE.md → AGENTS.md)

**Nada quebra.** Vaults criados antes da v1.3.0 guardam as instruções no `CLAUDE.md`, e todas as skills continuam lendo esse arquivo como alternativa — o Claude segue funcionando exatamente como antes.

Para que Codex, Cursor, Copilot e outros agentes também usem o seu vault, atualize o plugin e diga **"configurar meu segundo cérebro"** de novo. O setup detecta o vault antigo e *oferece* (nunca força):

1. copiar o conteúdo do seu `CLAUDE.md`, sem alterações, para um novo `AGENTS.md`;
2. trocar o `CLAUDE.md` pela ponte de uma linha `@AGENTS.md`;
3. guardar um backup em `archive/CLAUDE.pre-1.3.0.md`.

Na 1.3.0 o nome do plugin, do marketplace (`felipe-venturini`) e de todas as skills e agentes ficaram iguais, então as instalações se atualizaram no lugar. (A troca de nome para Alembra na 2.0.0 está na seção acima.)

---

## Privacidade

Tudo fica no seu computador. O Alembra não envia seus dados para lugar nenhum. Os únicos serviços externos envolvidos são o provedor de modelo que você escolheu e os conectores/servidores MCP que você ativar (por exemplo, Gmail para o pipeline de reuniões, Google Calendar para o daily brief) — e são opt-in.

Seu perfil e memórias ficam localmente em uma pasta oculta `.auto-memory/` dentro do vault.

---

## Perguntas frequentes

FAQ completo no [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

**O que é o Alembra?** Um plugin open-source de "segundo cérebro" que ensina um agente de IA (Claude, Codex ou qualquer agente compatível com `AGENTS.md`) a cuidar de um vault do Obsidian: atas, tarefas, briefs diários, revisões semanais, registros de decisão e busca no conhecimento, tudo em Markdown.

**Funciona com Codex / ChatGPT ou só com o Claude?** Com os dois. O Alembra traz manifestos para o Claude (`.claude-plugin/`), para o Codex (`.codex-plugin/`, `.agents/plugins/`) e para o formato portátil Agent Plugins (`integrations/agent-plugins/plugin.json`, dentro do pacote da release). As skills usam o padrão aberto Agent Skills e o vault usa `AGENTS.md`, então Cursor, GitHub Copilot, Gemini CLI e outros também funcionam.

**É gratuito?** Sim, licença MIT. Você só paga pelo agente de IA que já usa.

**Preciso saber Markdown?** Não. O agente escreve o Markdown para você.

**Posso usar sem Obsidian?** Pode — o plugin só precisa da pasta. O Obsidian é recomendado por causa do graph view e dos backlinks.

**Posso usar em português?** Sim. Diga o idioma preferido no setup (ou a qualquer momento) e o agente escreve atas, briefs e revisões nesse idioma. As pastas ficam em inglês por portabilidade; o conteúdo fica no seu idioma.

**Já uso o Alembra com o Claude. A atualização quebra meu vault?** Não. Veja [Atualizando da 1.2.x](#atualizando-da-12x-claudemd--agentsmd).

**Como tenho as notas no celular?** Use Obsidian Git (repo privado no GitHub acessado pelo app mobile do Obsidian) ou coloque o vault numa pasta de nuvem (Drive / OneDrive / Dropbox / iCloud).

---

## Créditos

**Co-autoria** de [Felipe Venturini](https://github.com/felipe-venturini) e [sioux1to1](https://github.com/sioux1to1).

Inspirado pela comunidade [Obsidian](https://obsidian.md) e construído sobre padrões abertos: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) e [Agent Plugins](https://agent-plugins.org).

---

## Roadmap

- Vídeo de demonstração e prints do vault no Obsidian
- Dados ao vivo para os especialistas de BI (conectores `~~analytics`)
- Mais domínios de especialistas e traduções: [sugira um](https://github.com/felipe-venturini/alembra/issues/new/choose)

Veja as [issues abertas](https://github.com/felipe-venturini/alembra/issues) e o [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) para o que já saiu.

---

## Contribuindo

Alembra é open source sob licença MIT. Contribuições são bem-vindas — de pessoas e de agentes de IA (comece pelo [`AGENTS.md`](https://github.com/felipe-venturini/alembra/blob/main/AGENTS.md)).

- **Bugs e sugestões** → [abra uma issue](https://github.com/felipe-venturini/alembra/issues)
- **Contribuições de código** → veja [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md)
- **Traduções** → adicione um arquivo `docs/README.{idioma}.md` e abra um PR

Se o Alembra te ajuda, uma ⭐ no GitHub ajuda outras pessoas a encontrá-lo.

🙌 **Primeira contribuição?** Escolha uma issue com o rótulo [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) ou [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). Uma tradução ou um novo especialista são ótimos primeiros pull requests, e nenhum dos dois exige programar.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## Apoie o Alembra

O Alembra é gratuito e mantido no tempo livre. Se ele te ajuda, você pode apoiar:

- **GitHub Sponsors** → [github.com/sponsors/felipe-venturini](https://github.com/sponsors/felipe-venturini)
- **PIX** → chave `7b48f914-f976-4da7-9f12-e14e27f520aa`

---

## Licença

MIT — livre para usar, modificar, distribuir e comercializar. Veja [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE).
