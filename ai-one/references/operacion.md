# Operation: backup, space, restore, updates, privacy, uninstall

## Contents
1. Backup
2. Space and archiving
3. Restore from a backup
4. Updating the skill
5. Changing template
6. Privacy after install
7. Uninstall

## 1. Backup

The artifact is not a backup. Ajustes shows a fixed "Sin respaldo" state (not dismissable) while `ajustes.respaldo.tipo` is `ninguno`.

**What a backup holds** (Git and ZIP alike):
- `datos/<coleccion>.json`: every document of every collection, with its id — this is what a full restore uses. Exclude `data/users/*` (per-viewer UI) and `meta/visitas`.
- The readable copy: `mocs/<area>/<project>.md` (moc.md section 8), `personas/<nombre>.md` (ficha, projects as `[[wikilinks]]`, facts with sources, the user's notes), `ajustes.json`, `estilo.md`.
- `archivo/AAAA-MM/…`: archived cards, history and projects (section 2).
- `version.json`: `{versionEsquema, versionSkill, fecha}`.

**Git** (GitHub private repo or local): a separate, **private** repo, never the public skill repo; a public one is red (permisos.md). At most one commit a day plus after important changes (a new project, a decision). Message `Ai-One AAAA-MM-DD`. Claude Code: the shell (`git -C <repo> …`); elsewhere a GitHub write connector if the user has one. If the push fails, record it in `loop/estado.mensaje`, write a `problema` notice after 3 days, and keep going. Update `respaldo.ultimo`.

**Downloadable ZIP** (non-technical users): the page builds it from the data it already has (the same layout, through the artifact's file-download capability), and a chat run can build it too; the page explains in plain words that "esta página no es un respaldo" and shows the date of the last download (`respaldo.ultimaDescarga`). With `recordarMensual`, Bandeja gets a reminder card once a month.

**Attachments**: the user chooses where (`ajustes.adjuntos.destino`: Drive, OneDrive or Git). Only important documents get copied ("Guardar copia" on the point); GitHub limits: files under 100 MB, repo under 1 GB (warn near it). The rest stays a link with a summary.

## 2. Space and archiving

Once a day the round estimates `meta/espacio` (esquema.md). The page's "Espacio" screen shows the percentage (always "estimado"), what takes the most per collection, and what was archived with its link.

- **70 %**: a notice in Ajustes and a card proposing to archive closed cards and history older than about 3 months.
- **90 %**: archive automatically **only if there is a destination** (Git, or Drive/OneDrive). Without one, delete nothing: a fixed band says "descarga el ZIP para liberar espacio"; after the user confirms the download (`respaldo.ultimaDescarga` newer than the band), the next round deletes closed cards older than 3 months.
- **100 %**: the round stops creating `info` cards and writes a `problema` notice (`clave: espacio`). Writes the user makes still go first.

**Archiving**: write the items to `archivo/AAAA-MM/` in the destination (Git commit, or a file in Drive/OneDrive, or the ZIP the user downloaded), then delete them from the db in batches of 50 **only after the write succeeded**. Their `historial` entries become `estado: archivado` with `archivoEnlace` (undo is no longer possible there; inbox.md section 8); MoC decisions keep `origen` and get `archivo`. An archived project leaves a stub (`estatus: archivado`, `archivoEnlace`).

## 3. Restore from a backup

An assistant **in chat** (the page can't do it), for when the artifact was lost or damaged, or the user wants to go back to a date. The non-technical user uploads the ZIP in the chat.

1. **From where and which date**: the backup repo or an uploaded ZIP; read `version.json`.
   - Has `datos/` → full restore. Only Markdown (an old backup) → projects, decisions and people come back; history, undo, rules and the outbox don't. Say so.
   - Older schema → migrate it in memory before loading (section 4). Newer schema than this skill → ask the user to update first.
   - Damaged or incomplete ZIP → say what's missing.
2. **Summary**: what comes back (projects, cards, rules, guide, people, outbox) and what doesn't (everything after the backup date).
3. **Load**: into a new artifact (install step 5, same template) or into the current one — if it has data, confirm and export it first. Take the lock (`loop/estado.tipo: restaurar`, `motivo: restaurando`), load in batches of 50, then:
   - every `colaSalida` item that wasn't `enviado`/`cancelado` comes back **`en-pausa`**, so nothing is sent twice; the user reviews it before "Reactivar";
   - every `marcas/*` is set to the backup date;
   - things mirrored outside (events, tasks, mirrors) are not touched: list them for the user to review;
   - test permissions again (permisos.md section 2);
   - ask how to fill the gap: read it as an archive (never as inbox) or only what's new from today.
4. Release the lock, set `meta/app` (`artefactoUrl` if new), and tell the user what came back and what didn't.

Cancelling changes nothing. No backup at all → offer to start from scratch (install).

## 4. Updating the skill

**Where it comes from**: Claude Code users pull the repo (README); everyone else downloads the release ZIP and replaces the skill in claude.ai (Settings → Capabilities → Skills). The page's update screen shows these steps with screenshots and a table of the version in each environment (`meta/app.versionesPorEntorno`), marking the one that runs the loop. After "Ya lo subí", the next run in that environment records its version; if it's still the old one, repeat the steps. On a phone: "hazlo desde la compu".

**Every environment that runs Ai-One needs the new version.** A skill older than the data's `versionEsquema` writes nothing and leaves a red notice "actualiza Ai-One en <entorno>" (version gate, esquema.md section 1).

**Steps**, the first time a new version runs:
1. Take the lock (`loop/estado.tipo: migrar`, `motivo: migrando`); the loop is stopped meanwhile.
2. Back up: a Git commit if there is Git. Without Git, ask the user to download the ZIP **and** copy the collections the migration will change into `respaldoMigracion/{coleccion}`. If that copy doesn't fit in the artifact, require the ZIP before going on.
3. If `versionEsquema` changed: run the migration in the release notes, in batches, pinned with `if_version`, recording progress in `loop/estado.mensaje`.
4. New tools → test their permissions first (permisos.md section 8). Refused → the version stays active without that feature (`funcionesApagadasPorPermiso`).
5. Success: update `versionEsquema`, `versionSkill`, `ultimaVersionVista`; delete `respaldoMigracion`; raise `novedadesVersion` with `novedadesPasos` if the page has something new to show (the "novedades" tour shows only those steps); release the lock; tell the user what changed in three lines.
6. **Failure** (also halfway): restore the copied collections (or the Git commit), keep the previous version active, release the lock, and write a red `problema` notice with what failed, "Reintentar" and "Omitir versión" (`versionOmitida`).

## 5. Changing template

All templates read the same schema, so switching needs no migration: publish the new template's `index.html` as a new version of the **same** artifact (same URL, so the data stays), with its declared capabilities, and update `meta/app.plantilla`. Ask first; tell the user the page will reload.

## 6. Privacy after install

The page's "Privacidad y exclusiones" lists what's excluded and, separately, **"Qué guarda Ai-One de mí"**: each collection with its count and where it lives (artifact, backup, mirrors).

- **Adding an exclusion**: the page counts what already matches (cards, decisions, a person page) and asks: "Borrar lo ya guardado que coincide" or "Conservar lo guardado, excluir solo lo nuevo" (`borradosPedidos`). The next round deletes the matches in the artifact, the backup and the mirrors, and says the Git history isn't cleaned by itself (and how to do it).
- **Removing an exclusion**: ask whether to read back as an archive or only what's new.

## 7. Uninstall

A checklist the page keeps in `meta/desinstalar`; each step has its link and "Hecho", and screens opened from it show "Volver a la lista de salida":
1. **Export** first (section 1).
2. **Stop the revisión automática**: delete the scheduled task in each environment, including ones in other environments (steps per environment).
3. **Watcher**: delete its cloud task.
4. **Mirrors**: freeze with a notice, or delete (moc.md section 9).
5. **Weekly review event** in the calendar.
6. **Mirrored tasks** in the task manager: keep or delete.
7. **Backup repo**: keep or delete (the user does it).
8. **The artifact**: keep or delete, with confirmation; deleting cannot be undone.
9. **Permissions per environment**: connector "always allow" settings, `.claude/settings.json` allow rules added by Ai-One, the ZIP uploaded to claude.ai.

Delete nothing yourself unless the user asks for that specific item, and confirm every permanent deletion first.
