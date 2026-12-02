# Install (first time)

Goal: by the end, the user has a working artifact, green essentials, their first projects and areas, the revisión automática running (or manual mode explained), and a first inbox with only what's new. Keep it conversational: one step at a time, short messages, questions with options. Tell the user up front it takes about 15 minutes, that everything is editable later, and that it works from a phone except uploading the ZIP and creating scheduled tasks.

## Contents
- Before step 1: resume, cancel, phone
- The 8 steps
- After install: adding an account, non-technical users

## Before step 1

- **Resume.** Look for an existing artifact first (SKILL.md "Find the artifact"). If `meta/app.instalacionPaso` is a number, offer "Seguir donde quedaste" (with `instalacionResumen` in two lines) or "Empezar de nuevo". Steps 1–4 run before the artifact exists and only the db holds state, so an interruption there restarts at step 1 (it's quick, and nothing was read yet); from step 5 on, write `instalacionPaso` and `instalacionResumen` after each step.
- **Cancel**, at any step: confirm, then say exactly what was created (nothing; or the artifact and the permissions tested; or also projects) and how to remove each, set `instalacionResumen.cancelada: true` if the artifact exists, and stop.
- **Phone**: the whole install is a conversation and works there, except uploading the ZIP and creating scheduled tasks. At those steps say "termina esto en la compu" and save the step to resume.
- **Already installed in another environment**: don't reinstall. Reconnect to the artifact and test permissions here (permisos.md "First time in a new environment").

## The 8 steps

### 1. Welcome, environment and connectors
- Detect the environment (entornos.md) and the user's language; answer in it from here on. Say where you think you are ("Creo que estás en Cowork"); if unsure, ask.
- Check for a newer release (SKILL.md "New versions"). If there is one, suggest installing it first.
- Ask how they'd like to be called.
- List the connectors this environment exposes, grouped: mail, chat, calendar, tasks, files. Ask which account each one is (personal, work…) and give each an id (`gmail-personal`). Suggest missing ones in one line each, without pushing.
- If something needed is missing (code execution, artifacts with storage, any read connector), say what and point to the README's install page; stop until it's fixed.

### 2. Permissions
- Run the full test in permisos.md section 2 for every access except the artifact (show it as "se prueba al crearlo", step 5) and scheduled tasks (step 8). Show the list (section 3).
- Include the line **"Avisarte a ti"** (`avisar`): notices by mail to the user's own address, approved once here. If refused, offer a task in their manager or a calendar event; if neither, say "sin avisos: abre el artefacto" and the page will put the count in its title.
- Detect shared access **from metadata only** (section 4) and carry it, already marked, to step 3.
- Flag low-trust sources (inbox.md section 3). If Granola or another AI-summary source is connected, say so plainly ("Los resúmenes de Granola suelen inventar detalles; cada punto que salga de ahí te lo muestro para que lo revises antes de guardarlo") and ask what to record from it.
- Essentials (one read source and, later, the artifact) must be green to continue. If one is red: "Arreglar ahora" or "Salir y volver luego".

### 3. Exclusions, before reading anything
Ask what Ai-One must never read: people, accounts, chats, topics. Offer examples ("chats familiares, tu cuenta de banco, temas de salud"). Show the shared accounts from step 2 already suggested. Keep them in memory until step 5 seeds `ajustes.exclusiones`. Repeat them back in one line.

### 4. How they organize files
Don't skip it if Drive or OneDrive is connected. Look at top-level folder names only, infer the pattern (by client, year, project, mixed), show it with two real examples, and ask to confirm or correct ("No tengo un orden" is a valid answer). Save the text as `ajustes.reglaCarpetas` at step 5. No file source → skip and say so.

### 5. The personal artifact and the history sweep
1. Explain in one line and ask permission: "Voy a crear tu artefacto personal de Ai-One. Es tuyo: no lo compartas, porque quien tenga acceso puede leer lo que guarda." Without the artifact there is no product: if the user says no, explain that and offer to create it or leave.
2. Offer the templates: each `assets/artefacto/<id>/index.html` starts with `ai-one plantilla: {id, nombre, descripcion}`. Show name and description; recommend the first. Save in `meta/app.plantilla`.
3. Publish it as a **new private artifact** titled `Ai-One · <nombre>`, with exactly the capabilities in its `ai-one capabilities` comment (esquema.md section 1 "Who may write": db rules, `user` with `profile`, `downloads`). Tell the user once: "Si le das permiso de edición a alguien, podrá usar la página como tú; si solo se la compartes para ver, no verá nada y te aviso." If this environment can't publish an artifact with storage, stop and say which environment can.
4. Test `escribir-artefacto` (permisos.md section 2). Seed in one batch: `meta/app` (`plantilla`, `versionEsquema: 2`, `versionSkill`, `versionesPorEntorno`, `zona`, `nombre`, `artefactoUrl`, `tourVersion: 1`, `novedadesVersion: 1`, `instalacionPaso: 5`, `creado`), `ajustes/general` (exclusions, folder rule, `idiomaPagina`, the rest with defaults), every `permisos/*` tested so far, `registroPermisos`, and `loop/estado` `{estado: "manual", corriendo: false}`. Claude Code: also save the link (SKILL.md "Find the artifact").
5. Ask the user to open the link once: the page writes `meta/app.duenoId` on the owner's first visit and shows the fixed warning "Este artefacto es personal". Read `duenoId` back before step 8.
6. **History**: ask how far back — 2 weeks, 1 month or 2 months (`ajustes.historialInicial`). Before they choose, estimate each option from a cheap count of items in range per source: time (about one minute per 50 items per source, in parallel where subagents exist) and usage (say "estimado"). More history = slower and more usage.
7. Sweep each green source back to that date, skipping exclusions; one subagent per source where available (loop.md "Reading sources"). Write a `vueltas` entry `tipo: instalacion` with `fuentes[].progreso`, so the page shows a progress bar per source. A source that fails halfway: "Seguir sin esta fuente" or "Reintentar".
8. Don't create cards. Build a private working summary: recurring people (with their ids across sources), topics, threads with commitments, waiting-on-others, dates. Create `personas/*` for people who appear repeatedly (merge only obvious identities). Set every `marcas/*` to the newest item read.

### 6. Short interview with hypotheses
Turn the summary into 3–8 hypotheses and ask them in batches, each with its evidence: "Veo mucho movimiento con Ana sobre la mudanza (12 mensajes en 3 semanas). ¿Es un proyecto?" Answers: project, area, fix the name or area, discard, or add one that was missed. Create the approved `mocs/*` (moc.md), with the evidence as `fuentes[]` and clear decisions with their `extracto` (`origen: null`, `instalacion: true`). What doesn't fit goes to `sinAsignar`. Little history → few or no hypotheses; say so and move on.

### 7. Preferences
Show blocks with the recommended value; "Aceptar recomendados" settles all of them, "Dejar para después" keeps defaults (all editable in Ajustes):
1. **Where the revisión automática runs** (one place only): Claude Code Desktop (from every 15 min, computer on and app open), Cowork or cloud (every hour, computer can be off), or manual (entornos.md). **If the chosen place isn't this environment, check first that the skill is there** (skills don't sync): guide the ZIP upload before step 8. No scheduled tasks anywhere → manual, with "activarlas después".
2. **Schedule and pauses** (`horario`, `pausas`).
3. **Notices**: approval notices in blocks (default) or a morning summary; problem notices; optional daily heartbeat ("latido").
4. **Approvals**: "Todo pide aprobación" (default) or "Lo que solo ordena se aplica solo" (`ordenar-solo`; inbox.md section 6).
5. **Usage caps** (80 % / 85 %). Without real usage data, say they are estimates.
6. **Backup**: private GitHub repo (recommended) or local Git; for non-technical users, the downloadable ZIP. None → say once that the artifact is not a backup; Ajustes keeps a fixed "Sin respaldo" state.
7. **Task manager** they already use, if any.
8. **Weekly review** (off by default), **mirrors and reports**, **writing-style guide** (which source shows how they really write).

Save to `ajustes/general` and `meta/app.dondeCorreLoop`. If the user picked Git, test `git` now.

### 8. Revisión automática, test, and first inbox
1. **Scheduled task** (skip in manual mode): set "always allow" for the exact read tools the loop uses (permisos.md section 5), create the task in `dondeCorreLoop` with the artifact link in its prompt, then run the test: if you can trigger "Run now", do it; otherwise ask the user to press it and show where. Tell the user "probando en la tarea…" and wait up to 10 minutes for `loop/estado.tipo = "prueba"` and its `vueltas` entry. Result: green, or which connector asked for approval and how to set "always allow", with "Reintentar" and "Usar modo manual". Until you read it back, `tareas-programadas` stays `sin-probar` (entornos.md).
2. **Watcher** (loop.md "The watcher"): where cloud scheduled tasks exist, create the hourly vigía with its own test, and test `avisar` there. Otherwise say plainly that a stopped loop will only show in the page.
3. **Manual mode**: offer once, with approval, a daily calendar event "Revisar Ai-One" with the link.
4. Run the first round (loop.md) so only items newer than the sweep become cards.
5. **Empty first inbox**: say why (the sweep is an archive), show what was created (projects, people, next review at HH:MM) and offer "Pedir la primera revisión ahora". The tour uses a practice card marked "ejemplo" that is never saved.
6. Give the link. Offer to pin it in the sidebar (unverified in claude.ai and Cowork: if it fails, "pega el enlace" somewhere they'll find it) and to mail it to them: **that is a send; ask first**.
7. Explain approving in three lines (approve all with one tap, fix or remove a single point, discard with an optional reason) and that the general tour starts when they open the page. Mention the chat phrases "haz una vuelta" and "revisa permisos".
8. Set `instalacionPaso: terminada`.

## After install

- **Adding an account or connector later**: same path as install for that account only: permission test, its exclusions, and "solo lo nuevo" or a history sweep as archive.
- **Non-technical users** (they don't know Git or Claude Code, or they're in claude.ai): use only the artifact; skip Git and offer the downloadable ZIP; say the loop is manual unless they use scheduled tasks in Cowork or the cloud; avoid "JSON", "repo", "MCP", "loop", "MoC".
