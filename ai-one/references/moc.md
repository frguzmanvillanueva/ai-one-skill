# MoCs (maps of content), people and mirrors

One MoC per project or area, always the same structure, so the user can scan any of them the same way. The MoC in the artifact is the **source of truth** unless the user says otherwise. The page calls them **"Proyectos y áreas"**; "MoC" never appears to the user.

## Contents
1. Two levels
2. Structure
3. Creating and reorganizing by hand
4. Focus, stalled, unassigned
5. Level: avisa or se adelanta
6. People
7. Times and tasks
8. Markdown copy (Obsidian-ready)
9. Mirrors and external reports
10. Weekly review

## 1. Two levels

- **Area**: a standard to keep ("entrenar 4 veces por semana", "cerrar el mes antes del 5"), measured by a source or checked by hand, with a periodic review. Areas don't end.
- **Project**: a goal, a deadline, milestones and an end. It lives in exactly one area. Its parts are milestones, not sub-projects.
- Something is a project when there's context worth keeping (people, decisions, files over time). A one-off task is a pending item inside a MoC, not a project.
- What doesn't fit yet goes to `sinAsignar` until the user places it.

## 2. Structure (esquema.md `mocs/{id}`)

**Header**: status, next step, deadline, next milestone, focus, level (avisa / se adelanta), last update. Areas add a **Standard** block: goal, how it's measured, last value, and "Marcar cumplido" (`estandar.cumplidoEn`).

**Sections**: summary and goal (or standard) · Mi cancha and "En cancha de otros" ("esperando a Laura desde hace 9 días", with "Recordar" and a ready draft) · milestones · decisions with date, origin and quote · people · sources (attachments included) · ideas with state · history (the shared history filtered by this MoC, with undo; inbox.md section 8).

On a phone: header and the two courts first; the rest in folded sections with a counter.

## 3. Creating and reorganizing by hand

The user can create a project or area (type, name, parent area, goal or standard, deadline, status), and rename, move, pause, close, archive or reopen one, directly: **the user wins**, these count as approved. Each change enters `historial` with `autor: usuario` and the same undo; the page shows "Guardado · Deshacer" for 5 seconds.
- **Rename** → keep the old name in `renombradoDe`; the next round fixes wikilinks in the Markdown copy and the mirror, and records it in the history.
- **Duplicate name**, **no area chosen** → the page asks before saving.
- **Close** with open pending items → ask what to do with them. **Close or archive** with an active mirror → ask what to do with it; default: freeze (section 9).
- **Archive** → `estatus: archivado`; the next round moves its full content to the backup (operacion.md section 2) and leaves a stub with `archivoEnlace`. Without a backup destination, archiving waits and says why.
- **Reopen** a finished or paused project → back to `activo`. An archived one comes back with the restore assistant limited to that project (operacion.md "Restore").
- There is no "delete project": only close or archive.
- A manual edit that overlaps an approved point leaves that point in conflict; the page warns and the skill re-proposes it (inbox.md section 7).

## 4. Focus, stalled, unassigned

- **Focus of the week**: up to 3 projects and 1 area. Marking a fourth asks which one leaves. Without the weekly review, the first round on Monday asks the focus as a `foco` point; if the user doesn't answer, keep the previous focus.
- **Stalled**: a project with no movement for `ajustes.estancadoDias` (7), or an area past its review, gets `banderas.estancado: true` and a card with why (waiting on someone, no next step, deadline passed) and one proposal: pause, close, or a concrete next step. Clear the flag as soon as something moves.
- **Unassigned**: the page shows a counter in Proyectos y áreas and a notice in Bandeja when there are more than 10 items or the oldest is over 7 days. From the list: move to a project, create a project and move it there, discard, open the source.

## 5. Level: avisa or se adelanta

`mocs.nivel` (and `ajustes.fuentes.<cuenta>.nivel` per source), default `avisa`.
- **avisa**: cards propose; nothing more.
- **se-adelanta**: when a card needs a reply or follow-up, the round also prepares the draft (a `borrador` point in the same card), so the work arrives done. It **never sends**: the draft goes through the normal approval.
Show the level in the MoC header and on each card that came from it. It doesn't change what needs approval; `ajustes.aprobaciones` does (inbox.md section 6).

## 6. People

Each person has a **wiki page** (`personas/{id}`), the people counterpart of a MoC, inside the Proyectos tab. One per person with all their identifiers (phone, emails, Slack user). In MoCs refer to people by id.

What the page shows:
- **Ficha**: name, role and organization, relationship, preferred channel, last contact.
- **Proyectos**: every MoC that lists them, with their role there (derived from `mocs.personas` and `rolesPersonas`).
- **Entre ustedes**: what the user owes them (`miCancha` with their `personaId`) and what they owe the user (`canchaOtros`), across projects, with days waiting.
- **Datos**: facts Ai-One learned (`datos[]`), each with source and date. New facts arrive as `persona-dato` points; the user can edit or delete any.
- **Notas**: the user's own text. Ai-One never rewrites it.
- **Línea de tiempo**: decisions, applied points, messages sent and delegations that involve them, newest first.

Rules:
- **Never record sensitive data** about a person: health, religion, politics, sexuality, finances, legal trouble, or anything said in confidence. The card can say there's something to read, not the content.
- Facts come only from non-excluded sources; excluded people get no page at all. "Excluir a esta persona" opens Privacy (operacion.md).
- `ultimoContacto` and project links update on their own; facts and merges always need approval.
- **Merging**: the skill proposes it as a point; the user can also ask from a page ("Es la misma que…", which creates the point, already approved because the user asked). The merged ids go to `unidaCon`. **Separar** is the standard undo of that merge.
- People pages are private; mirrors never include them.

## 7. Times and tasks

- Anything with a time is proposed as an `evento` point → the calendar in `ajustes.calendarioDestino`, linked back to the MoC. Guests make it a send (inbox.md section 2).
- With a task manager (`ajustes.gestorTareas`), approved pending items are mirrored there (`miCancha[].espejoTarea`). Each round reads back completions, **edits and deletions** and turns them into proposals (completion of a mirrored task may close the item directly: the user did it). If the manager fails, the item stays in the artifact marked `sin-espejar` and is retried next round.

## 8. Markdown copy (Obsidian-ready)

With a Git backup, each round that changed a MoC also writes `mocs/<area>/<project>.md` in the backup repo:
- Front matter with `id`, `tipo`, `estatus`, `area`, `fechaLimite`, `actualizado`, `tags`.
- Wikilinks for people (`[[Ana]]`), areas and related projects; hashtags for status (`#activo`, `#estancado`). After a rename, update the links that pointed to the old name.
- Each decision as a line with its date, a link to its source and the extract as a quote:
  ```markdown
  - 2026-12-01 · Deducir colegiaturas — [correo](https://mail…) · 1 dic
    > "sí, mételas como deducibles este año"
  ```
- The folder opens directly as an Obsidian vault. Ai-One never reads this copy back; the artifact wins.

## 9. Mirrors and external reports

A **mirror** is a read-only status page of one project for other people. It is a **separate static artifact** with only approved fields (`espejos/{id}.contenido`), never raw message text, never people pages, and it **never reads the personal db**.

1. **Configure** in the project (`mocs.espejo`): sections to share (status, next step, milestones, progress), with whom, whether it updates itself, its language, and which contact the footer shows ("Para pedir un cambio, escribe a <dueño>", mail or WhatsApp).
2. **Preview** what the reader will see, then **approve the first publication** (`pendiente-aprobacion`). The next round publishes it **private** (`publicado-privado`) and writes the link.
3. **Share by hand**: the artifact tool can't change who sees an artifact. The page shows the link and three steps; the user marks "Ya lo compartí con X" → `compartido`.
4. **Updates**: with `actualizarSolo`, each round republishes when approved content changed, with "actualizado hace…" and "qué cambió desde la última vez". A **new section** always needs approval. Telling readers about a change is a message through the outbox, only if the owner chooses.
5. **Stop sharing**: *freeze* (the next round republishes with "ya no se actualiza" and no new data; `congelado`) or *delete* (a round can't delete an artifact on its own: `borrado-pedido`, the owner confirms it in chat or deletes it by hand with the steps shown). Removing people's access is always by hand ("Ya lo quité").
6. A reader who can't open claude.ai artifacts gets the **periodic report** instead: `espejo.reporte` (to whom, how often, by mail, same content as the mirror). Each report is a draft in the outbox, always approved.
7. A reader's request arrives through their usual channel and becomes a card like any message.

## 10. Weekly review

Off by default (`ajustes.revisionSemanal`). When on, a 15-minute view on its day: unassigned, stalled, waiting on others, what got done, and the focus choice; below, a private journal (`revisiones.diario`, never shared) and the draft of the external report (through the outbox). Progress is saved per block (`revisiones/{semana}.bloques`). If it's skipped, offer it in Bandeja until next Monday; never generate a report without approval. The calendar event for it is created once, with approval.
