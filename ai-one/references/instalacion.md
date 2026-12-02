# Install (first time)

Goal: by the end, the user has a working artifact, green essentials, their first projects and areas, and a first inbox with only what's new. Keep it conversational: one step at a time, short messages, questions with options. Tell the user up front it takes about 15 minutes and that everything is editable later.

If a step can't be done in this environment, say so, skip it, and note it in `ajustes` so a later session can finish it.

## 0. Before step 1

- Detect the environment (entornos.md) and the user's language (answer in it from here on).
- Check for a newer release (SKILL.md "New versions"). If there is one, suggest installing it first.
- Ask how they'd like to be called.

## 1. Connectors and permissions

1. List the connectors this environment exposes (your own tool list). Group by kind: mail, chat, calendar, tasks, files. Ask which account each one is (personal, work…) and give each an id (`gmail-personal`).
2. Suggest missing ones that would help, in one line each, without pushing ("Si usas Slack en el trabajo, conectarlo deja leer tus menciones").
3. Detect scheduled tasks (entornos.md). If there are none, say now that the loop will be manual and mention Cowork's scheduled tasks as an option.
4. Run the full test in permisos.md section 2 for everything except the artifact (it doesn't exist yet) and scheduled tasks (step 7). Show the list (section 3).
5. Flag shared access (section 4). Don't continue until the user decides what to do with each shared account.
6. Flag low-trust sources (inbox.md "Low-trust sources"). If Granola or another AI-summary source is connected, say so plainly ("Los resúmenes de Granola suelen inventar detalles; cada punto que salga de ahí te lo muestro para que lo revises y corrijas antes de guardarlo") and ask what to record from it (pending items, decisions, agreements, dates, summary). Save to `ajustes.fuentes.<cuenta>`; editable later in Settings.

## 2. Exclusions, before reading anything

Ask what Ai-One must never read: people, accounts, chats, topics. Offer examples ("chats familiares, tu cuenta de banco, temas de salud"). Save to `ajustes.exclusiones` once the artifact exists (keep them in memory until then). Repeat them back in one line.

## 3. How they organize files

If a file connector or local file system is available: look at top-level folder names only (Drive root, Documents, the folder the user points to). Infer the pattern (by client, by year, by project, mixed), show it with two real examples, and ask to confirm or correct. Save the confirmed text as `ajustes.reglaCarpetas`. No file source → skip and say so.

## 4. Create the personal artifact (with permission)

1. Explain in one line what it is and ask permission to create it ("Voy a crear tu artefacto privado de Ai-One; solo tú lo ves").
2. Offer the templates: each `assets/artefacto/<id>/index.html` starts with a comment `ai-one plantilla: {id, nombre, descripcion}`. Show the name and one-line description of each and let the user pick (recommend the first if they don't care). All templates share the same data, so they can switch later (operacion.md "Changing template"). Save the choice in `meta/app.plantilla`.
3. Publish the chosen `index.html` as a **new private artifact** titled `Ai-One · <nombre>`, with the capabilities listed in its `ai-one capabilities` comment (at least `db` and `user`). Use whatever artifact tool this environment has. If the environment can't publish an artifact with storage, stop: Ai-One can't run here; tell the user which environment can.
4. Test `escribir-artefacto` (permisos.md section 2). Then seed, in one batch: `meta/app` (with `plantilla`, `versionEsquema`, `versionSkill`, `idioma`, `zona`, `nombre`, `tourVersion: 1`, `creado`), `ajustes/general` (exclusions and folder rule so far, the rest with defaults), every `permisos/*` row tested so far, `registroPermisos` entries, and `loop/estado` `{estado: "manual", corriendo: false}`.
5. Claude Code only: save `~/.ai-one/config.json` `{artifactUrl}`.
6. Give the user the link. Each page has its own guided tour on first visit (section "Page tours"), where the user sets that page's preferences; they can skip it for now or forever.

## 5. Initial sweep, as an archive (never as inbox)

1. Ask how far back: 2 weeks, 1 month or 2 months (`ajustes.historialInicial`). More history = slower and more usage; say so.
2. Read each green source back to that date, skipping exclusions. Use one subagent per source where subagents exist (loop.md "Reading sources"); otherwise one at a time.
3. Don't create cards. Build a private working summary: recurring people (with their ids across sources), recurring topics, threads with commitments, waiting-on-others, dates.
4. Create `personas/*` for people who appear repeatedly (merging identities only where it's obvious, like the same email address; anything doubtful becomes a point later).
5. Set every `marcas/*` to the newest item read. From now on, only what's newer becomes cards.

## 6. Short interview with hypotheses

Turn the summary into 3–8 hypotheses and ask them in batches, with the evidence in a few words:
"Veo mucho movimiento con Ana sobre la mudanza (12 mensajes en 3 semanas). ¿Es un proyecto?"
For each yes: project or area? Which area does the project belong to? Goal and deadline, if they know. Create the approved `mocs/*` with the standard structure (moc.md), attaching the evidence as `fuentes[]` pointers and any clear decision with its `extracto`. What doesn't fit anywhere goes to `sinAsignar`.

## 7. Preferences (all editable later in the artifact)

In chat, ask only what needs a permission test or decides where things run: items 1 and 5 below (where the loop runs, backup). Everything else is seeded with its default and the user sets it in the page tours. If the user prefers to settle it all now in chat, ask the rest too and add each field to `ajustes.revisados`.

The full list, with a recommended default each time:

1. **Where the loop runs** (only one): Claude Code recommended (adaptive 15–30 min while the app is open), or Cowork (hourly, works with the computer asleep), or manual. In 0.1 every option starts manual; scheduling arrives in 0.2 — record the choice in `meta/app.dondeCorreLoop`. Daily hours and pauses.
2. **Notices**: by mail when there's something to approve (default), or other channels their connectors allow. Active from 0.2 (manual mode doesn't need them).
3. **Approvals**: everything goes through the user (default).
4. **Usage caps** for the 5-hour window and the week (defaults 80 % / 85 %). In environments without real usage data, explain they'll be estimates.
5. **Backup**: GitHub private repo (recommended) or local Git; for non-technical users, a downloadable backup. If none, warn once that the artifact isn't a backup.
6. **Task manager** they already use, if any.
7. **Weekly review**: optional, off by default (0.4).
8. **Mirrors and external reports**: who, which projects, how often, what format (0.4; save answers now).
9. **Writing-style guide**: suggest it and ask which source shows how they really write (0.4; save the answer).

Save everything to `ajustes/general`. If the user picked Git, test `git` now (permisos.md).

## 8. First inbox

Run one round (loop.md) so only items newer than the sweep become cards. Then explain how to approve in three lines: approve all with one tap, remove or fix a single point without archiving the rest, discard with an optional reason. Mention "ai-one vuelta" to run a round by hand and "ai-one revisa permisos" after fixing a connector.

## Page tours (the page does this; the skill seeds and respects it)

Each page shows its own tour the first time the user visits it: what the page is for, then **that page's preferences**, each with its current value (default or what the install learned) to confirm or change in place. Buttons on every step: "Siguiente", "Saltar por ahora" (shows again next visit), "No volver a mostrar" (that page, forever). Unconfirmed preferences keep their default and appear as "sin revisar" in Settings. Confirming adds the field to `ajustes.revisados`.

| Page | Preferences it walks through |
|---|---|
| Bandeja | default view (by project) and the other views, `aprobaciones`, `topePendientes`, `caducarInformativo`, discard reason chips |
| Mi cancha | `diasRecordatorio`, what counts as "this week", whether red permissions show here |
| Proyectos | areas, days before a project is flagged stalled, `revisionSemanal` (0.4) |
| Fuentes y permisos | `exclusiones`, per-source `fuentes` (low-trust sources like Granola: what to record, review before approving), shared accounts |
| Personas | relationship labels, which facts Ai-One may propose, hidden people |
| Ajustes | `horario` and `pausas`, `avisos`, `topes`, `respaldo`, `gestorTareas`, template, language |

When the skill adds something to a page in a new version, it raises that page in `meta/app.toursPorPagina`; the page shows only the new steps.

## Non-technical users

Signals: they don't know what Git or Claude Code are, or they're in claude.ai. Then: use only the artifact; skip Git and offer a downloadable backup (the page can export); say the loop is manual unless they use Cowork's scheduled tasks; avoid words like "JSON", "repo", "MCP".
