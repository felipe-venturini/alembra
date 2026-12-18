<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — segundo cerebro con IA para Obsidian (Claude Code, Codex y cualquier agente AGENTS.md)

**Convierte tu agente de IA en un segundo cerebro proactivo: actas de reuniones, tareas, resúmenes diarios y decisiones, guardados como Markdown simple en tu propio vault de Obsidian.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 Disponible en: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **Documentación y guías** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **Sitio web** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ ahora se llama Alembra.** El mismo plugin con un nombre nuevo (v2.0.0). ¿Ya usas Mind++? Tu vault no necesita cambios y la instalación migra sola; consulta [Actualizar desde Mind++](#alembra-2).

**Alembra es un plugin gratuito y de código abierto de segundo cerebro con IA para Obsidian.** Funciona con [Claude](https://claude.ai/download) (app de escritorio y Claude Code), con [OpenAI Codex](https://developers.openai.com/codex) y con cualquier agente que lea [`AGENTS.md`](https://agents.md) y [Agent Skills](https://agentskills.io): Cursor, GitHub Copilot, Gemini CLI y más. Convierte reuniones en notas estructuradas, sigue tus compromisos por cliente y proyecto, te da un resumen cada mañana y una revisión semanal, registra decisiones como ADR y envía preguntas de negocio a 68 especialistas de solo lectura. Todo queda en Markdown en un vault de [Obsidian](https://obsidian.md) que es tuyo: sin base de datos, sin dependencia de un proveedor y sin que el plugin envíe tus datos a ningún sitio.

**Descargar → [última versión](https://github.com/felipe-venturini/alembra/releases/latest)** · **Instalar en → [Directorio de plugins de Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [otros agentes](#other-agents)**

| **2.800+** | **100+** | **0** | **600.000+** |
|:---:|:---:|:---:|:---:|
| instalaciones | organizaciones | desinstalaciones hasta ahora | cargas, cero errores |

<sub>Claude plugin analytics, del 20 de sep. al 16 de dic. de 2026.</sub>

---

## ¿Nunca usaste esto? Empieza aquí.

**Obsidian** es una app gratuita ([obsidian.md](https://obsidian.md)) que lee una carpeta de archivos de texto `.md` (Markdown) en tu computadora y la muestra como un cuaderno bonito y enlazado. Como todo es texto simple, **tus notas son tuyas para siempre**: sin suscripción y sin un proveedor que pueda desaparecer.

**Un agente de IA** —Claude ([claude.ai/download](https://claude.ai/download) o la línea de comandos `claude`), Codex (la app de escritorio de ChatGPT o la línea de comandos `codex`) u otro— puede leer y escribir archivos en tu computadora. Al instalar Alembra, el agente aprende una forma concreta de organizar tus notas en esa carpeta: cuando dices "tuve una reunión con Juan", escribe el acta, extrae las tareas y actualiza tu lista de pendientes.

**No necesitas ser desarrollador.** No necesitas saber Git ni YAML. Alembra se encarga de la estructura; tú solo conversas con tu agente.

> 💡 **¿Qué es la "terminal"?** Es la app donde se escriben comandos: **Terminal** en macOS, **PowerShell** en Windows. Cuando veas un bloque de código, cópialo, pégalo en la terminal y pulsa Enter. Si usas solo las apps de escritorio (Claude o ChatGPT), casi no la necesitarás.

---

## ¿Por qué Alembra?

- **Sin dependencia de proveedor**: tus datos son archivos `.md` legibles en cualquier editor
- **Sin dependencia de modelo**: el mismo vault funciona con Claude, Codex y cualquier agente compatible con `AGENTS.md`
- **Privacidad por defecto**: todo queda en tu carpeta, en tu computadora
- **Nativo de Obsidian**: propiedades tipadas, vistas de **Bases** listas (reuniones, decisiones, ideas, por cliente), plantillas y tareas en formato **Tasks/Dataview**
- **La IA procesa, tú confirmas**: nada se mueve ni se borra sin tu aprobación
- **Proactivo**: muestra tareas vencidas y clientes sin contacto sin que lo pidas
- **Multilingüe**: funciona en el idioma en que escribas

---

## Funciona con

| Host | Cómo funciona | Instalación |
|------|------|------|
| **Claude desktop** | Plugin (13 skills + 68 subagentes) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | Plugin vía marketplace (skills + subagentes) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Plugin vía marketplace (skills) + 68 agentes nativos de Codex | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

El vault se configura con un archivo **`AGENTS.md`**, el estándar abierto que leen la mayoría de los agentes, más un `CLAUDE.md` de una línea que lo importa para que Claude cargue las mismas instrucciones.

---

## Míralo en acción

Pegas una transcripción (o solo dices *"tuve una reunión con ACME sobre el lanzamiento del Q1: aprobaron el presupuesto y Ana envía el plan revisado el viernes"*). Alembra escribe tres cosas:

**1. El acta de la reunión** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. La lista de tareas** — `Tasks ACME.md` recibe `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, en el formato que entiende el plugin **Tasks** de Obsidian.

**3. El panel del cliente** — `ACME.md` recibe *Última reunión: [[2026-12-17 Q1 launch kickoff]]*, y su tabla de **Bases** incrustada lista todas las reuniones y decisiones de ACME.

A la mañana siguiente, *"brief"* muestra la agenda, lo que está vencido y que el plan de Ana vence el viernes.

---

## Inicio rápido en 5 minutos

### 1. Instala las herramientas

| Herramienta | Qué hace | Link |
|------|------|------|
| **Un agente de IA (obligatorio)** | Ejecuta el plugin; elige uno | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | Navegador visual de tus notas (muy recomendado) | [obsidian.md](https://obsidian.md) |
| **Sincronización (opcional)** | Copia de seguridad y acceso desde cualquier lugar: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive o Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. Elige dónde vivirá tu vault

Elige una carpeta en tu computadora. Ahí se guardarán todas las notas, reuniones y decisiones.

- **Lo más simple**: crea una carpeta como `~/Documents/Alembra`
- **Con copia en la nube automática**: créala dentro de una carpeta sincronizada (`~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` o iCloud Drive)
- **Usuario avanzado**: usa [Obsidian Git](https://github.com/Vinzent03/obsidian-git) para versionar el vault en un repositorio privado de GitHub

### 3. Instala el plugin Alembra

<a id="claude-desktop-app"></a>
#### App de escritorio de Claude

**Recomendado — desde el directorio oficial de plugins de Claude:** abre **[Alembra en el directorio de plugins de Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** y pulsa **Instalar**. Las actualizaciones llegan solas.

**Opción 1: desde el archivo**

1. Descarga el archivo [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Abre Claude → **Configuración** → **Plugins**
3. Arrastra el archivo `.plugin` al panel (o haz clic en **Instalar desde archivo**)

**Opción 2: desde el marketplace (recibe actualizaciones):** en Claude → **Configuración** → **Plugins**, agrega un marketplace con la URL `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Dentro de Claude Code (v2.1.275+), en un paso:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

O desde la terminal:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Reinicia Claude Code (`/quit` y vuelve a abrir).

<a id="codex"></a>
#### Codex (CLI)

Pega en la terminal:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

O, después de agregar el marketplace, instálalo con `/plugins` dentro de Codex.

**App de escritorio de Codex (ChatGPT / Codex):** la app comparte la configuración de plugins (`~/.codex`) con la línea de comandos. Ejecuta los dos comandos de arriba una vez en la terminal, reinicia la app y Alembra aparecerá en **Plugins**. Usa las skills en lenguaje natural o con una mención `@alembra`.

<a id="codex-agents"></a>
##### Instala los 68 agentes especialistas en Codex (recomendado)

Los plugins de Codex instalan skills pero no agentes, así que Alembra incluye sus agentes en el formato nativo de Codex en [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents). Elige una forma:

- **Automática:** dentro de tu vault, dile a Codex **"configura mi segundo cerebro"** y acepta la oferta de instalar los agentes. El setup los copia a `.codex/agents/` del vault.
- **Manual, solo este vault** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Manual, para todos los proyectos:** copia los mismos archivos a `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

¿Sin la caché del plugin? Ejecuta `git clone https://github.com/felipe-venturini/alembra.git` y copia desde `alembra/integrations/codex/agents/`. Reinicia Codex y pregunta *"¿qué agentes de Alembra puedes usar?"*: deberías ver nombres como `vault-researcher`. Sin estos archivos Alembra sigue funcionando en Codex con subagentes genéricos.

<a id="other-agents"></a>
#### Gemini CLI

Alembra es una [extensión de Gemini CLI](https://geminicli.com/docs/extensions/) (también aparece en la [galería de extensiones](https://geminicli.com/extensions/)). En la terminal (fuera de una sesión de Gemini):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

Acepta el aviso y abre Gemini CLI en la carpeta de tu vault (`cd ~/Documents/Alembra && gemini`). Compruébalo con `/extensions list` (debe aparecer **alembra** con 13 skills) y di **"configura mi segundo cerebro"**.

- **Actualizar:** `gemini extensions update alembra` (o instala con `--auto-update`).
- **Qué incluye:** las 13 skills, un archivo de contexto que indica a Gemini que lea el `AGENTS.md` del vault y los 68 especialistas como subagentes de solo lectura.
- **Instrucciones del vault:** por defecto Gemini CLI lee `GEMINI.md`, no `AGENTS.md`. El setup ofrece crear un `GEMINI.md` de una línea (`@AGENTS.md`).
- **Desinstalar:** `gemini extensions uninstall alembra`. Tus notas no se tocan.

#### Cursor, Copilot, Gemini CLI y otros agentes

Cualquier agente compatible con [Agent Skills](https://agentskills.io) usa las skills de Alembra directamente:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

Consulta en la documentación de tu agente cuál es su carpeta de skills.

### 4. Abre tu agente en la carpeta del vault

- **Apps de escritorio (Claude, ChatGPT/Codex):** selecciona la carpeta del paso 2 como carpeta del proyecto.
- **Línea de comandos (`claude`, `codex`):** entra en la carpeta (`cd ~/Documents/Alembra`) y ejecuta `claude` o `codex` desde ahí.

### 5. Ejecuta el setup

Dile a tu agente:

> **"configura mi segundo cerebro"**

El setup te pregunta por tu contexto (clientes, productos, herramientas), crea las carpetas, escribe un **`AGENTS.md`** personalizado (más el puente `CLAUDE.md`), crea vistas de Obsidian Bases y plantillas, y ofrece programar el resumen diario y la revisión semanal.

### 6. Empieza a usarlo

- Di **"brief"** cada mañana → agenda del día, tareas vencidas y seguimientos
- Di **"tuve una reunión con X"** después de cada llamada → el agente escribe el acta y actualiza tus tareas
- Di **"weekly review"** cada viernes → el agente consolida la semana

---

## Qué incluye el plugin

### 13 skills

Las skills siguen el formato abierto [Agent Skills](https://agentskills.io) y funcionan en todos los hosts de arriba.

| Skill | Qué hace | Ejemplo |
|------|------|------|
| `setup-alembra` | Crea tu vault desde cero (o actualiza uno existente) | "configura mi segundo cerebro" |
| `user-profile` | Guarda tu perfil profesional y personal | "actualiza mi perfil" |
| `new-meeting` | Convierte transcripciones o notas en actas con tareas | "tuve una reunión con X" |
| `meeting-prep` | Prepara una reunión: últimas actas, tareas, temas | "prepara la reunión con X" |
| `capture-idea` | Captura rápida de ideas, clasificadas solas | "anota esto: …" |
| `new-decision` | Registra una decisión (ADR) | "registra una decisión" |
| `knowledge-search` | Busca en el vault con síntesis y fuentes | "¿qué sé sobre X?" |
| `stakeholder-update` | Informe de estado para cliente o proyecto | "estado de X" |
| `daily-brief` | Resumen matutino: agenda, vencidas, seguimientos | "brief" |
| `weekly-review` | Cierre del viernes: hecho, en riesgo, siguiente | "weekly review" |
| `process-inbox` | Clasifica archivos sin destino, con confirmación | "procesa el inbox" |
| `process-meeting-emails` | Correos de Gemini / Fireflies / Otter → actas | "procesa los correos de reuniones" |
| `specialist` | Envía la pregunta a especialistas con un juez que arbitra | "/specialist marketing …" |

### 68 agentes

Los agentes son subprocesos autónomos y de solo lectura. Claude Code los ejecuta como subagentes nativos; en Codex se instalan como agentes nativos (ver arriba); en otros hosts las skills `specialist` y `knowledge-search` los ejecutan como subagentes genéricos o dentro de la conversación.

| Agente | Qué hace | Cuándo |
|------|------|------|
| `vault-researcher` | Lee muchos archivos sin saturar la conversación | Cuando `knowledge-search` encuentra >15 archivos |
| `vault-auditor` | Revisión de salud del vault | A pedido o semanal |
| `specialist-judge` | Árbitro: elige especialistas y concilia sus informes | Vía `specialist` |
| `marketing-*` | BI, medios, SEO, redes, planificación, cuentas, creatividad, producción, operaciones | `specialist marketing` |
| `tech-*` | Ingeniería e infraestructura | `specialist tech` |
| `finance-*` | Contraloría y operaciones financieras | `specialist finance` |
| `hr-*` | Personas: CHRO, business partner, reclutamiento, formación, cultura | `specialist hr` |
| `dp-*` | Departamento de personal: nómina, beneficios | `specialist dp` |
| `legal-*` | Asesoría legal y cumplimiento (DPO/LGPD) | `specialist legal` |
| `admin-*` | Administración e instalaciones | `specialist admin` |

### Tareas programadas

El setup ofrece programarlas con el programador de tu host o con una línea de cron lista para usar (`claude -p` / `codex exec`):

| Tarea | Cuándo | Skill |
|------|------|------|
| Daily brief | 8:00, días laborables | `daily-brief` |
| Weekly review | 17:00, viernes | `weekly-review` |
| Correos de reuniones | Cada 2 horas | `process-meeting-emails` |
| Auditoría del vault | 9:00, lunes | `vault-auditor` |

---

## Cómo se organiza tu vault

Alembra crea y mantiene esta estructura; tu agente sabe dónde va cada cosa.

```
AGENTS.md               ← instrucciones del vault, leídas por cualquier agente
CLAUDE.md               ← puente de una línea (@AGENTS.md) para Claude
clients/{client}/       ← una carpeta por cliente
  {Client}.md           ← panel: contactos, proyectos, estado (+ vista Bases)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← documentos de apoyo
  Tasks {Client}.md     ← tareas pendientes
products/               ← tus productos (si tienes)
operational/            ← trabajo interno, configuración
personal/               ← proyectos y metas personales
shared/                 ← plantillas, vistas Bases (.base), adjuntos
inbox/                  ← elementos sin destino
archive/                ← cerrados: se mueven aquí, nunca se borran
```

> 💡 **En Obsidian:** abre `shared/bases/Meetings.base` para ver todas las reuniones como tabla. Instala el plugin comunitario **Tasks** para que las fechas `📅` de las tareas funcionen como filtros y recordatorios.

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Actualizar desde Mind++ (1.x) a Alembra 2.0

Mind++ pasó a llamarse **Alembra** en la v2.0.0. Es el mismo plugin, con las mismas skills, agentes y formato de vault. **Tus notas no necesitan ningún cambio.** Una carpeta `Mind++`, el título `# Mind++ — vault instructions` o tareas programadas `mind-plus-plus-*` siguen funcionando.

- **Claude Code y app de Claude (desde el marketplace):** el marketplace indica que `mind-plus-plus` ahora es `alembra`, y la instalación y la configuración migran solas en la próxima actualización. Para adelantarlo: `claude plugin marketplace update felipe-venturini`, luego `/reload-plugins` o reinicia.
- **App de Claude (archivo `.plugin`):** instala [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) y elimina Mind++ para que las skills no aparezcan dos veces.
- **Codex:** `mind-plus-plus@felipe-venturini` se queda en la 1.3.0, porque Codex no sigue los renombrados: sigue funcionando, pero sin nuevas actualizaciones. Para recibir la 2.0 en adelante: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`.
- **Otros agentes (git clone):** el repositorio pasó a `felipe-venturini/alembra` y GitHub redirige la dirección antigua. `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- Los comandos con namespace cambian: `/alembra:daily-brief` en lugar de `/mind-plus-plus:daily-brief`. Las peticiones en lenguaje natural siguen igual. La skill de configuración ahora es `setup-alembra`; `setup-mind-plus-plus` sigue como alias en la 2.x.
- ¿Ves `Plugin "mind-plus-plus" not found in marketplace`? Tu Claude Code es anterior al soporte de renombrado: actualízalo, o ejecuta `claude plugin uninstall mind-plus-plus@felipe-venturini` y `claude plugin install alembra@felipe-venturini`.

---

## Actualizar desde 1.2.x (CLAUDE.md → AGENTS.md)

**Nada se rompe.** Los vaults creados antes de la v1.3.0 guardan sus instrucciones en `CLAUDE.md`, y todas las skills lo siguen leyendo. Para que Codex y otros agentes también usen tu vault, actualiza el plugin y vuelve a decir **"configura mi segundo cerebro"**. El setup *ofrece* (nunca obliga) copiar tu `CLAUDE.md` a un nuevo `AGENTS.md`, dejar `CLAUDE.md` como puente `@AGENTS.md` y guardar una copia en `archive/CLAUDE.pre-1.3.0.md`.

---

## Privacidad

Todo queda en tu computadora. Alembra no envía tus datos a ningún sitio. Solo intervienen el proveedor de modelo que elegiste y los conectores que actives (por ejemplo Gmail o Google Calendar), y son opcionales. Tu perfil vive en la carpeta oculta `.auto-memory/` del vault.

---

## Preguntas frecuentes

**¿Funciona con Codex/ChatGPT o solo con Claude?** Con ambos, y con Cursor, Copilot, Gemini CLI y otros agentes compatibles con `AGENTS.md`.

**¿Es gratis?** Sí, licencia MIT. Solo pagas el agente de IA que ya usas.

**¿Necesito saber Markdown?** No. El agente lo escribe por ti.

**¿Puedo usarlo sin Obsidian?** Sí, solo necesita la carpeta, pero Obsidian es muy recomendable.

**¿Funciona en español?** Sí. Indica tu idioma en el setup y el agente escribirá en él. Las carpetas quedan en inglés por portabilidad.

**Ya uso Alembra con Claude. ¿La actualización rompe mi vault?** No. Ver [Actualizar desde 1.2.x](#upgrading).

Más preguntas en el [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

---

## Créditos

**Coautores:** [Felipe Venturini](https://github.com/felipe-venturini) y [sioux1to1](https://github.com/sioux1to1). Inspirado por la comunidad de [Obsidian](https://obsidian.md) y basado en estándares abiertos: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) y [Agent Plugins](https://agent-plugins.org).

---

## Hoja de ruta

- Video de demostración y capturas del vault en Obsidian
- Datos en vivo para los especialistas de BI (conectores `~~analytics`)
- Más dominios de especialistas y traducciones: [sugiere uno](https://github.com/felipe-venturini/alembra/issues/new/choose)

Consulta los [issues abiertos](https://github.com/felipe-venturini/alembra/issues) y el [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md) para ver lo que ya salió.

---

## Contribuir

Alembra es código abierto (MIT). Errores e ideas → [abre un issue](https://github.com/felipe-venturini/alembra/issues). Código → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md). Si Alembra te sirve, una ⭐ en GitHub ayuda a que otros lo encuentren.

🙌 **¿Primera contribución?** Elige una issue con la etiqueta [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) o [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). Una traducción o un nuevo especialista son un gran primer pull request, y ninguno requiere programar.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## Licencia

MIT: libre para usar, modificar, distribuir y comercializar. Ver [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE).
