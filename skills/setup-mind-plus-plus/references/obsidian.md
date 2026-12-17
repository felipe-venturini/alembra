# Obsidian assets — conventions, Bases, templates, settings

Reference for `setup-mind-plus-plus` (Step 4b). Write these files **only if they do
not exist yet** — never overwrite a user's file. Everything here also works with
notes created before v1.3.0 (they are matched by tag and folder as a fallback).

---

## 1. Note properties (frontmatter)

Every note Mind++ creates has `title`, `date` and `tags` (as before) plus a typed
`type` property so Obsidian **Bases** can query it. Link-valued properties are
quoted wikilinks.

| Note | Properties |
|------|-----------|
| Meeting | `type: meeting`, `client: "[[{Context}]]"`, `participants: [...]` |
| Decision (ADR) | `type: decision`, `client: "[[{Context}]]"` (omit for org/personal), `status: Proposed \| Accepted \| Deprecated \| Superseded`, `superseded_by: "[[NNN Title]]"` (only when superseded) |
| Idea | `type: idea`, `client: "[[{Context}]]"` (if any), `status: open \| done \| dropped` |
| Client / product dashboard | `type: client` or `type: product`, `status: active \| paused \| closed` |
| Tasks file | `type: tasks`, `client: "[[{Context}]]"` |

---

## 2. Task format (Obsidian Tasks + Dataview compatible)

```markdown
- [ ] Send the revised proposal [owner:: Ana] ([[2026-12-17 Kickoff]]) 📅 2026-12-20
- [x] Share the deck [owner:: Me] ([[2026-12-10 Review]]) 📅 2026-12-12 ✅ 2026-12-11
```

- Due date: `📅 YYYY-MM-DD` **at the end of the line** (Tasks plugin signifier).
- Done date: `✅ YYYY-MM-DD` appended when the task is checked.
- Owner: Dataview inline field `[owner:: Name]`.
- Source: wikilink to the note the task came from, in parentheses.
- Keep the existing sections: `## Open (our side)`, `## Waiting on others`,
  `## Completed (last 30 days)`, `## History`.

**Reading tasks:** accept both this format and the legacy one
(`- [ ] Action — due YYYY-MM-DD — owner: Name`). Never rewrite legacy lines unless
the user asks; new or edited lines use the format above.

---

## 3. Bases (`shared/bases/`)

Obsidian Bases (core plugin) turns these properties into live tables. Create:

### `shared/bases/Meetings.base`
```yaml
filters:
  or:
    - 'type == "meeting"'
    - file.hasTag("meeting")
views:
  - type: table
    name: All meetings
    order:
      - file.name
      - client
      - date
      - participants
  - type: table
    name: By client
    groupBy:
      property: client
      direction: ASC
    order:
      - file.name
      - date
```

### `shared/bases/Decisions.base`
```yaml
filters:
  or:
    - 'type == "decision"'
    - file.hasTag("adr")
views:
  - type: table
    name: All decisions
    order:
      - file.name
      - status
      - client
      - date
  - type: table
    name: By status
    groupBy:
      property: status
      direction: ASC
    order:
      - file.name
      - client
      - date
```

### `shared/bases/Ideas.base`
```yaml
filters:
  or:
    - 'type == "idea"'
    - file.hasTag("idea")
views:
  - type: table
    name: Open ideas
    filters:
      not:
        - 'status == "done"'
        - 'status == "dropped"'
    order:
      - file.name
      - client
      - date
```

### `shared/bases/Context.base` — embedded in every dashboard
`this` is the note that embeds the base, so one file serves every client.
```yaml
filters:
  or:
    - client == this
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Meetings
    filters:
      or:
        - 'type == "meeting"'
        - file.hasTag("meeting")
    order:
      - file.name
      - date
      - participants
  - type: table
    name: Decisions
    filters:
      or:
        - 'type == "decision"'
        - file.hasTag("adr")
    order:
      - file.name
      - status
      - date
```

Add `![[Context.base]]` under a `## Meetings & decisions` heading in each new
dashboard. For existing dashboards, offer it — do not add silently.

---

## 4. Templates (`shared/templates/`)

For notes the user creates by hand (Obsidian core **Templates** plugin variables).

### `shared/templates/Meeting.md`
```markdown
---
title: "{{title}}"
date: {{date:YYYY-MM-DD}}
type: meeting
client: "[[]]"
tags:
  - meeting
participants: []
---

# {{title}}

## Agenda
## Notes
## Decisions
## Next steps
- [ ] Action [owner:: ] 📅 YYYY-MM-DD
```

### `shared/templates/Decision (ADR).md`
```markdown
---
title: "{{title}}"
date: {{date:YYYY-MM-DD}}
type: decision
status: Proposed
client: "[[]]"
tags:
  - adr
  - decision
---

# ADR-NNN: {{title}}

## Status
Proposed — {{date:YYYY-MM-DD}}

## Context
## Decision
## Consequences
## Alternatives considered
```

### `shared/templates/Idea.md`
```markdown
---
title: "{{title}}"
date: {{date:YYYY-MM-DD}}
type: idea
status: open
tags:
  - idea
---

{{title}}
```

### `shared/templates/Client dashboard.md`
```markdown
---
title: "{{title}}"
date: {{date:YYYY-MM-DD}}
type: client
status: active
tags:
  - client
---

# {{title}}

**Last meeting:** —
**Tasks:** [[Tasks {{title}}]]

## Contacts
## Active projects
## Recent decisions
## Meetings & decisions
![[Context.base]]
```

---

## 5. Obsidian settings (offer, never impose)

Only if the vault has a `.obsidian/` folder, and only after the user confirms,
set these keys **when they are absent** (never change a value the user already set;
keep every other key):

- `.obsidian/app.json`: `"attachmentFolderPath": "shared/attachments"`,
  `"useMarkdownLinks": false`, `"newLinkFormat": "shortest"`
- `.obsidian/templates.json`: `"folder": "shared/templates"`

Recommend (do not install) the community plugins that read the task format:
**Tasks** and, optionally, **Dataview**. Bases and Templates are core plugins.
