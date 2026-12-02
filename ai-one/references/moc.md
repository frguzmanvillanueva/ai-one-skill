# MoCs (maps of content)

One MoC per project or area, always the same structure, so the user can scan any of them the same way. The MoC in the artifact is the **source of truth** unless the user says otherwise.

## Two levels

- **Area**: a standard to keep (e.g. "train 4 times a week", "close the month before the 5th"), measured by a source or checked by hand, with a periodic review. Areas don't end.
- **Project**: has a goal, a deadline, milestones and an end. It lives in exactly one area. Its parts are milestones, not sub-projects.
- Something is a project when there's context worth keeping (people, decisions, files over time). A one-off task is a pending item inside a MoC, not a project.
- What doesn't fit yet goes to `sinAsignar` until the user places it.

## Structure (esquema.md `mocs/{id}`)

**Header**: status (active, paused, waiting, done), next step, deadline, next milestone, focus of the week (up to 3 projects + 1 area across all MoCs), last update.

**Sections**: summary and goal (or standard) · pending in two columns — *your court* and *others' court* ("waiting on Laura for 9 days", with a reminder and a ready draft) · milestones · decisions with date, origin and quote · people · sources · notes and ideas with state (new, evaluating, discarded, converted) · history.

## Stalled

A project with no movement for `ajustes.estancadoDias` (default 7), or an area past its review period, gets `banderas.estancado: true` and a card with: why you think it stalled (waiting on someone, no next step, deadline passed) and one proposal: pause it, close it, or a concrete next step. Clear the flag as soon as something moves.

## People

One card per person with all their identifiers (phone, emails, Slack user). When two seem to be the same person, propose a merge as a point; never merge on your own. In MoCs refer to people by id.

## Times and tasks

- Anything with a time (meeting, deadline with an hour) is proposed as an `evento` point → calendar, linked back to the MoC.
- If the user has a task manager (`ajustes.gestorTareas`), approved pending items are mirrored there and completions are read back each round. Otherwise they live only in the artifact.

## Markdown copy (Obsidian-ready)

When the user has Git backup, each round that changed a MoC also writes `mocs/<area>/<project>.md` in the backup repo:

- Front matter with `id`, `tipo`, `estatus`, `area`, `fechaLimite`, `actualizado`, `tags`.
- Wikilinks for people (`[[Ana]]`), areas and related projects; hashtags for status (`#activo`, `#estancado`).
- Each decision as a line with its date, a link to its source (enlace and date) and the extract as a quote:
  ```markdown
  - 2026-12-01 · Deducir colegiaturas — [correo](https://mail…) · 1 dic
    > "sí, mételas como deducibles este año"
  ```
- The folder opens directly as an Obsidian vault. Ai-One never reads this copy back; the artifact wins.

## Mirrors (0.4)

Each MoC can publish a read-only status mirror for other people: only approved status, never raw message text. Ai-One creates it private; **the user shares it by hand** (the artifact tool can't change who sees an artifact).
