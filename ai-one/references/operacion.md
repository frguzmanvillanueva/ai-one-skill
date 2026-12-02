# Operation

## Backup (Git)

- The artifact is not a backup. If the user has no Git, say so once at install and offer the page's downloadable export.
- Backup repo: **private**, separate from the public skill repo. Layout: `mocs/<area>/<project>.md` (moc.md), `archivo/AAAA-MM/<tarjetaId>.json` (archived cards with their sources and extracts), `ajustes.json`, `personas.json`, and `personas/<nombre>.md` (one note per person: ficha, projects as `[[wikilinks]]`, facts with sources, the user's notes).
- When: at most one commit a day plus after important changes (a new project, a decision). Message: `Ai-One AAAA-MM-DD`. If push fails, record it in `loop/estado.mensaje` and keep going.
- Claude Code: use the shell (`git -C <repo> …`). Elsewhere: a GitHub write connector if the user has one; otherwise skip Git and use the export.
- Attachments: the user chooses where (Drive, OneDrive or Git). Only important documents go to Git; respect GitHub limits (files under 100 MB, repo under 1 GB). The rest stays as a link to its origin with a summary.

## Growth

- Closed cards and history older than about 3 months: write them to `archivo/` in Git, then delete them from the db in batches of 50 **only after the commit succeeded**. MoC decisions keep their `origen` and get `archivo` (link to the JSON).
- `meta/espacio.pct` over 70 % → card proposing the archive (or a downloadable export if there's no Git).
- Undo works only while the item is still in the artifact; archived items are restored by hand.

## Updating the skill

1. Before using a new version for the first time: back up (Git commit or ask the user to download the export).
2. If `versionEsquema` changed: run the migration described in the release notes, in batches, pinned with `if_version`. Record progress in `loop/estado.mensaje`.
3. New tools in the new version → test their permissions first (permisos.md section 8).
4. Tell the user what changed in three lines and raise `meta/app.tourVersion` if the page has something new to show.
5. If the migration fails: stop, restore from the backup, keep using the previous version, and tell the user exactly what failed.
6. Update `meta/app.versionSkill` and `ultimaVersionVista`.

Where to get it: Claude Code users pull the repo (README); everyone else downloads the release ZIP and uploads it in claude.ai (Settings → Capabilities → Skills). If the loop runs in Cowork or the cloud, the ZIP must be updated there too.

## Changing template

All templates read the same schema, so switching needs no migration: publish the new template's `index.html` as a new version of the **same** artifact (same URL, so the data stays), with its declared capabilities, and update `meta/app.plantilla`. Ask first; tell the user the page will reload.

## Uninstall

When the user asks, list everything that stays active and how to remove each (permisos.md section 8): connector settings, allow rules, scheduled tasks, the artifact, the backup repo, the uploaded ZIP. Delete nothing yourself unless the user asks for that specific item, and confirm permanent deletions first.
