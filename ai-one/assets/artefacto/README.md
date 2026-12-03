# Artifact templates: the page contract

Each `<id>/index.html` here is one of the templates the user can choose for their personal artifact. All of them follow this contract and `references/esquema.md`, so users can switch without migrating. The template builder follows this file; where it and esquema.md disagree on a field, esquema.md wins.

Status: **pending** — the templates come from the prototype session.

## Contents
1. File rules
2. Owner guard
3. Global bar and navigation
4. Hoy (home)
5. Bandeja
6. Mi cancha
7. Proyectos y áreas (and Personas)
8. Colas
9. Ajustes
10. Shared pieces: Buscar, source panel, copy-this-phrase box, error screen, tour
11. Visible vocabulary
12. Accessibility and layout
13. What the page writes

## 1. File rules

- Top of the file: `<!-- ai-one plantilla: {"id":"…","nombre":"…","descripcion":"one line"} -->` and `<!-- ai-one capabilities: … -->` with exactly the capabilities in esquema.md section 1 "Who may write" (db rules, `user` with the `profile` scope, `downloads`).
- State lives in `db`, read live with `onSnapshot`. It works with an empty db; no seed data in the HTML. Only the tour's practice card is hard-coded (marked "ejemplo", never saved).
- **Every value from the db is set with `textContent`** (it's third-party data). Never `innerHTML` with db values; build links only from `enlace` fields that start with `https://`, plus `mailto:` and `https://wa.me/<digits>` built from a person's stored contact for the outbox.
- Signature **"por frguzman"** next to the title and in Ajustes (fixed text in the HTML).
- The page never sends mail, chat or push: only a skill run can. It shows the band, the bell and a count in the page title.
- Every write goes through one `guardar()` layer (esquema.md section 1: 1-second lease that expires on its own, re-read, only touched fields as nested objects, `version + 1`) and follows "the user wins" (section 13). The page has no `if_version`.
- Light and dark theme from `prefers-color-scheme` **and** a `data-theme` attribute on `<html>` if present.

## 2. Owner guard

- On load, ask the `user` capability: `isOwner()` and `canEdit()`. If `meta/app.duenoId` is empty and the owner is here during install, write `user.id()` there (a record; the guard never compares ids).
- **Owner, or someone with edit access** (`canEdit()`): the full page. An editor sees a small line "Estás usando la página de <nombre>"; their decisions carry `porId`. Their visit goes to `visitas/{viewerId}` with `puedeEditar: true`.
- **Anyone else**: show no data at all, only "Esta página es personal de <nombre>. Si buscas el estatus de un proyecto, pídele su enlace de estatus." `set` their own `visitas/{viewerId}` (`puedeEditar: false`); if the write is refused (a view-only visitor), do nothing else.
- **Owner**: if any `visitas` document with `puedeEditar: false` has `ultima > meta/app.visitasVistasEn` (`Date.parse`), a red alert "Tu artefacto personal está compartido", naming who (`user.profiles`), with the steps to stop sharing and "Ya lo dejé de compartir". Ajustes lists who else used the page with edit access, and says "Si compartes la página solo para ver, no me entero".
- **Viewer unknown** (`user` is null, no answer within 5 seconds, a call is missing or rejects, or returns null/undefined): don't block — show the page as to the owner and write no visit. Call the functions `isOwner()`, `canEdit()`, `id()`; they are not properties of `me()`.
- The visitor screen reads only `meta/app.nombre`; it subscribes to nothing else.
- A fixed line from install onward, in the footer and in Ajustes: "Este artefacto es personal: no lo compartas. Quien tenga acceso puede leer lo que guarda." Never say the data is "protected".

## 3. Global bar and navigation

Present on every screen. Desktop: bar at the top; phone: five icons with labels at the bottom (Ajustes in the overflow or as the fifth, the template decides), alert folded into one line.

- **Tabs**: Hoy · Bandeja (with count) · Mi cancha · Proyectos (Personas inside) · Colas (delegations and outbox, with count) · Ajustes.
- **Pill of the revisión automática**, text plus color, never color only: "próxima en 12 min", "corriendo", "atrasada · la compu estaba apagada", "trabada", "en pausa · fuera de horario", "tope alcanzado", "vacaciones", "manual: háblale a Ai-One". Tapping it opens the revisión automática screen (counter, log, settings). Computed from `loop/estado` (`proxima`, `alarmaRetrasoMin`, `motivo`; references/loop.md section 1).
- **Buscar** (magnifier), **"Pedirle algo a Ai-One"** (a delegation with no origin) and, separate with another icon, **"Escribir un mensaje a alguien"** (the composer).
- **Bell**: `avisos`, `problema` first, then `advertencia`, then the day's `ok` smaller; badge = unseen problems and warnings.
- **One alert band** below the bar with the most serious open item, in this order: artifact shared (owner guard), version gate / update failed, permission lost, revisión automática late or stuck, the watcher not running, failed send, approved messages waiting over a day (manual mode), no backup, space, new version. "+N más" opens the list. The band uses `aria-live="polite"`.
- **Back rule**: "Volver", "Cerrar", "Cancelar" and a final "Seguir"/"Listo" return to the screen the user came from, with what they had there (same card, same step). The written default is used only without an origin (direct link or reload). Screens opened from the uninstall checklist show "Volver a la lista de salida".
- **Phone rule**: on a narrow screen, opening a card opens the one-card-at-a-time view, and Ajustes opens the short version (vacations and pauses, notices, state of the revisión automática and backup, the three fixed rows; the rest read-only). Both have "Abrir versión completa". Same page, another layout; no other URL.
- **Deep link**: if the URL has `#t-…`, open that card (verify the platform passes anchors; otherwise open Hoy).

## 4. Hoy (home)

The landing page. On top, the focus of the week. Four blocks with their count and first 3 rows: **Por aprobar** (priority 3 first), **En tu cancha** (pending items of the focus projects), **Esperando a otros** (with days), **Por salir** (outbox with time). Below: **Lo último que hice** (may be folded behind one link; open, the last 5 applied actions, `aplicadaSola` ones included, each with undo).

States: first day ("tu primera revisión es a las HH:MM" + the tour); all clear ("nada te espera" + next review); back after days (`ultimaVisitaDueno` older than `diasSinAbrirParaResumen`: offer the summary of what happened); manual mode (the phrase to ask for a round); loading (skeleton); read error (section 10). Coming from a notice with cards to approve → open Bandeja directly. Each owner visit writes `meta/app.ultimaVisitaDueno`.

## 5. Bandeja

Contract details in `references/inbox.md` sections 1 and 5.
- **List**: grouped by chat, person or project (switch; default `ajustes.vistaBandeja`), sorted by priority; each card shows state, sources, age, "resultado de tu encargo", "caduca en N días". Filters by state (Vencidas included). "+N en espera por el tope" footer. Band "revisión corriendo: tus cambios entran en la siguiente" while `loop/estado.corriendo`, and "tomada por la revisión" on cards with `tomadaPorVuelta`. Multi-select with "Aprobar seleccionadas" (internal points only) and "Descartar lo informativo de más de 7 días". Empty: "bandeja en cero". First visit: how to approve in three lines.
- **Card detail**: title, why, priority, points (action, destination, sources, state). Actions and the blocks (sospechoso, esperando permiso, con error, conflicto, resultado) exactly as inbox.md section 5. "Aprobar todo" skips `sale` points and shows "falta ver el borrador (N)". After approving: "Aprobada · se aplica en la revisión de las HH:MM" and a 5-second "Deshacer"; "Deshacer aprobación" while `tomadaPorVuelta` is null.
- **Event points** show date, time, zone, calendar, guests and clashes. **Attachment points** show name, size, summary, "Guardar copia" / "Solo el enlace" (over 100 MB: link only).
- **Fix a point**: editable text and the destination selector (projects and areas, "Sin asignar", "Proyecto nuevo…").
- **Discard**: optional reason chips, free text, or none; "Deshacer descarte".
- **Conflict**: two columns (stacked on a phone), "Lo que aprobaste" / "Cómo está ahora el proyecto", differences highlighted, who changed it, the new proposal below.
- **History**: everything applied, sent, discarded and reverted, with origin card and undo when possible; "no se pudo deshacer · Reintentar"; "archivado: ya no se puede deshacer aquí" with the link. **Confirm undo** lists what it drags (changes on top, event with guests, mirrored task, sent, mirror) and lets the user undo all or pick (inbox.md section 8).
- **Phone**: one card at a time, points folded, big buttons (approve, fix, discard, delegate), next card.

## 6. Mi cancha

Keeps its design. Computed from `miCancha` and `canchaOtros` across all MoCs (esquema.md section 7). Rows of "Mi cancha" by `estado`, with **Hecho** (optional note and link), **Ver detalle** (sources, notes, history), **Delegar a Ai-One** (goal + borrador/resultado; the row shows "esperando borrador" or "Ai-One trabajando"), **Posponer** (`pospuestoHasta`) and **Pasar a otro** (moves it to "En cancha de otros"). Beside it, **"En cancha de otros"**, with days waiting and "Recordar" (the reminder draft in the outbox). "Esta semana" follows `ajustes.semanaTermina`; red permissions show here if `permisosRojosEnCancha`.

## 7. Proyectos y áreas (and Personas)

- **List**: areas with their projects, status, next step, flags (stalled, proposed, focus), the focus on top (3 projects + 1 area; a fourth asks which leaves), the unassigned counter, filters. A link to Personas.
- **Project or area detail** (references/moc.md section 2): header with level (avisa / se adelanta) and, for areas, the Standard block with "Marcar cumplido"; sections; history filtered by this MoC. Phone: header and both courts first, the rest folded with counters.
- **Edit by hand** in place, with "lo que edites gana" and "Guardado · Deshacer"; warning "Esto deja 1 propuesta en conflicto".
- **Create or reorganize**: type, name, parent area, goal or standard, deadline, status; rename, move, pause, close, archive, reopen (moc.md section 3).
- **Unassigned**: move, create project and move, discard, open source.
- **Personas**: list (search, filter by relationship and project) and a wiki page per person (moc.md section 6), with "Es la misma que…", "Separar" and "Excluir a esta persona". Names link to their page everywhere.
- **Mirror** ("página de estatus para compartir"): sections, with whom, updates itself, language, footer contact, preview, approve first publication, approve a new section, copy link, "Ya lo compartí con X", stop sharing (freeze or delete), periodic report (moc.md section 9).
- **Weekly review** (when on): the blocks, journal, report draft; progress saved per block.
- **Copy and sync** (if there's Git or a task manager): state of the Markdown copy, attachments, mirrored tasks, last sync.

## 8. Colas

- **Delegations**: priority, state ("en cola", "trabajando", "lista", error, waiting for permission), when the next round is; raise/lower priority, edit note, cancel, see result, "Pedir revisión ahora".
- **Outbox**: each item with recipient, channel, text, project and when it goes out, then its state; the options per state in references/delegar.md section 4. Edits are blocked while `enviando`.
- **Draft for approval**: the full draft (recipient, channel, text, attachments, project) with approve, edit, change recipient or channel, attachments, "Copiar y enviar yo", discard.
- **Draft to copy** (no send permission): copy, "Ya lo envié yo", how to grant the permission, open the channel on a phone.
- **Composer**: recipient and channel, text, attachments, project; "Mandar a la cola de salida"; "Pedírselo a Ai-One mejor".

## 9. Ajustes

- **Index**: every preference grouped (privacy, notices, approvals, revisión automática, usage, backup, tasks, weekly review, mirrors, folders, language) with its current value, plus the skill version and the signature. Badges: new version, no backup (fixed, not dismissable), space over 70 %, red permission. **Three fixed rows**: "Privacidad y exclusiones", "Revisión automática", "Cuentas conectadas".
- **One preference**: a one-line explanation, current value, default, when it takes effect ("en la siguiente revisión"), "Volver al valor por defecto". Settings that live outside the artifact show "pendiente: se aplica en la revisión de las HH:MM" then "aplicado", or the steps and "Ya lo cambié" (`pendientesAplicar`). A preference that needs a new permission links to Cuentas conectadas. "Apagada por permiso" for `funcionesApagadasPorPermiso`.
- **Approvals**: "Todo pide aprobación" (default) / "Lo que solo ordena se aplica solo" (`aprobaciones`), and "aprobar envíos sin abrir el borrador" per person (off).
- **Revisión automática**: where it runs, schedule and pauses, frequency, delay alarm, vacations and exceptions, caps (5 h and week), connector retries, level per source or project, "Cambiar dónde corre" (the 4-step assistant is done in chat; show the steps and the phrase). The counter (running, next, last, where, usage) and the **rounds log** (time, duration, usage as "% de tu límite" — never the word "tokens" —, new and errors per source, read / excluded / filtered by rule) with "¿Falta algo?". "Liberar y reintentar" on a stuck round; "Correr igual una vez" when capped.
- **Cuentas conectadas**: per connector and account: state (text + icon), last good read, fix in plain words for the user's environment and link ("hazlo desde la compu" on a phone if needed), "Reconectar", "Ya lo arreglé", "Ver tarjetas esperando permiso", "Dejar de usar", "Agregar cuenta o conector"; the permission log below.
- **Rules**, **Writing-style guide** (with its change log and "Revertir"), **¿Está sirviendo?** (references/aprendizaje.md).
- **Backup and export**: type, last backup, "Descargar ZIP" (the page builds it), date of last download, "Recordármelo cada mes", import or restore (the phrase for the chat assistant).
- **Version**: notes, permissions it will ask for, the per-environment version table, the manual ZIP steps with "Ya lo subí", "Recordar después", "Omitir esta versión".
- **Space**: percentage ("estimado"), what takes most per collection, archived items with links, the 90 % band "descarga el ZIP para liberar espacio".
- **Privacidad y exclusiones**: the exclusion list, "Qué guarda Ai-One de mí", and the add-exclusion flow with match counts (references/operacion.md section 6).
- **Uninstall**: the checklist in `meta/desinstalar` (operacion.md section 7).
- **Ver el tour otra vez**; language (`idiomaPagina`, `idiomaEscritura`); template.

## 10. Shared pieces

- **Buscar**: one field over the data already loaded: cards, projects and areas, people, decisions, sent messages, rules. Results grouped by type with date and state; filter by type or date. Empty: recent people and projects. No results: say archived items live in the backup, and offer "Pedirle a Ai-One que lo busque en mis fuentes" (a search delegation). It never searches the sources itself.
- **Source panel**: connector, account, date, the saved extract (decisions), "Abrir en su app" **only when `enlace` exists** — never invent a link; otherwise the data to find it (account, person, date, subject) with "Copiar datos". States: deleted message (the extract remains), account no longer connected, archived (link to the backup).
- **Copy-this-phrase box** (manual mode, and wherever something waits for the next round without a scheduled loop): the exact phrase (any phrase SKILL.md lists, e.g. "aplica lo aprobado", "haz una revisión", "revisa permisos", "agrega una cuenta", "deja de usar una cuenta", "restaura mi página desde un respaldo", "cambia la plantilla de mi página", "revisa mi página"; in English "apply what I approved", "run a review", …), "Copiar", and a link to claude.ai.
- **Error screen** (full screen when the page can't read or save): one sentence of what happened and what to do. Saving retries **3 times** automatically; then whatever the user typed stays on screen to copy (`ui.sinGuardar`). Cases: offline (read what's loaded, saving disabled), claude.ai session closed, no write permission (read-only), data from a newer schema (don't write; link to update), artifact deleted or moved, full (link to Space). Never lose a user decision silently.
- **Tour**: one general tour of 5 steps over the real page: (1) this is a card and this is how you approve, (2) nothing goes out without your approval, (3) your projects, (4) the pill and what to do when it's red, (5) where to ask for help. It uses the practice card marked "ejemplo", never applied or saved. Next, Back, Skip, Finish; one step per screen on a phone. Shows when `ui.tourVistoVersion < meta/app.tourVersion`. The **novedades** tour shows only `meta/app.novedadesPasos` when `ui.novedadesVistaVersion < novedadesVersion`.

## 11. Visible vocabulary

Internal names never appear. Use: "Proyectos y áreas" (MoCs), "revisión" / "revisión automática" (round / loop), "Bandeja", "Mi cancha" and "En cancha de otros", "Colas", "cola de salida", "cuentas conectadas" (connectors), "página de estatus para compartir" (mirror), "Ai-One" for the assistant (never "Claude", except for products: Claude Code, claude.ai settings). **Every** fixed string follows `ajustes.idiomaPagina` (Spanish or English): one dictionary `{es, en}` in the page, switched live, no string outside it. English names: Today · Inbox · My court · Projects · Queues · Settings; "Ai-One" stays. "Inbox" is the English name; the jargon ban on "inbox" applies to Spanish text only. Screens shown before `ajustes` can be read (loading, visitor) follow `navigator.language` (`es*` → Spanish, else English). Text the page writes to the db (`historial.que`, "Hacer a mano: …") is in the active language and never translated afterwards. Never show raw field names, state ids (`prueba-fallida`), `JSON.stringify` output, "skill", "JSON", "vigía" (say "el aviso de fallas") or collection names ("Loop", "Marcas"): map each to a plain label. Data the user or sources wrote is never translated.

## 12. Accessibility and layout

- Contrast **WCAG AA**; every state has an icon and text, never color alone.
- Everything reachable by keyboard, with visible focus.
- Touch targets at least **44 px** on a phone.
- The alert band and save confirmations use `aria-live`.
- Light and **dark theme**; respect "reduce motion".
- Desktop first; approving, fixing, delegating and pausing must work on a phone.

## 13. What the page writes

Always through `guardar()`: lease, re-read, only the touched fields, `version + 1`. The conflict baseline is the document **as it was when the screen or sheet was drawn**, not at save time; if what the user touched changed underneath, keep their input on screen and in `ui.sinGuardar` (never close the dialog or clear the form before the write succeeds) and say "Cambió mientras decidías". New ids: `<prefix>-f-AAAAMMDD-<random>`; new point ids inside a card: the next free `ptN`. A point with no `estado` is `nueva` everywhere (filters, counts and the card-state rules).
- **Only `data/users/{viewerId}/ui` skips `guardar()`**: one writer per viewer, written with `update` (never a whole-document `set`). It also holds `ayudas: {<id>: true}` (dismissed help) and `recordarVersionDespues`. **No `localStorage` or `sessionStorage`, ever.**
- Cards: one point at a time in `puntos.{id}`, plus the recomputed card `estado` (esquema.md precedence). **Never `cola`**: a card in `cola` can be opened (Buscar, `#t-…`) but shows "En espera por el tope" with no decision buttons. Point `decision`, `porId`, `decididaEn`, `nota`, `motivo`, `texto`/`cambios` + `editadoPorUsuario`, `destinoElegido`, `borradorVisto`, `marcadoImportante`, extra points with `origen: usuario`, card `motivoDescarte` (cleared when the discard is undone).
- Point `estado` the page may set: `aprobada`, `descartada`, `nueva` (undo, only while `tomadaPorVuelta` is null, re-checked inside `guardar()`); `delegada` / `cambios-pedidos` in the same action that creates or updates the `delegadas` item; `en-salida` + `salidaId` in the same action that creates the `colaSalida` item (composer, "Escribir el mensaje yo", "Copiar y enviar yo"); `a-mano` with its "Hacer a mano" Mi cancha item ("Lo hago yo"). Undoing a discard restores the exact previous state: every discard (and every page change of a point `estado`) writes a `historial` entry with `estadoAnterior: [{campo: "puntos", id: "ptN", antes: <the whole previous point>}]`, which Historial's undo uses. Everything else (`aplicada`, `revertida`, `con-error`, `conflicto`, `vencida`, `esperando-permiso`) is the skill's.
- **A whole new card** only for "Es la misma que…" (people merge): `origen: usuario`, one `persona` point with `destino: {id: personaId, version: null}`, `cambios: {unirCon}`, already `aprobada`. Nothing else creates cards.
- **`pedidos/{id}`** for requests that need the skill: "Dejar de usar" an account, "Separar" people, "Leer lo anterior" when removing an exclusion. "Archivar" and "No es un proyecto" (on a `propuesto` project) set `estatus: archivado` with a `historial` entry (moc.md section 3); the next round moves the content to the backup. The page never deletes data itself.
- MoCs and people: manual edits, Mi cancha changes, focus, mirror settings, merges requested — each with a `historial` entry `autor: usuario`.
- `historial` undo of db-only changes, `deshacerPedido`; `reglas` by the user; `estilo/guia` edits and reverts; `delegadas` (new, priority, note, cancel, "Volver a delegar" → `cambios-pedidos` with the note appended to `historialCambios`, never overwriting `nota`; "Reintentar" on `con-error` → `pedida`, `intentos: 0`); `colaSalida` (new from the composer, edit, cancel, "Ya lo envié yo", "Sí, salió", "Reenviar", "Reactivar", "Reintentar" on `fallo` → `aprobado` with a new `aprobadoEn`); `ajustes/general`; `permisos.reprobar`; `loop/solicitud`; `loop/estado.liberarPedido`; `avisos.visto`; `meta/app.duenoId` (only when empty, the viewer `isOwner()` and `instalacionPaso` is a number — never create `meta/app`), `ultimaVisitaDueno`, `visitasVistasEn`, `versionOmitida`; `meta/espacio.limiteSupuesto`; `visitas/{viewerId}` (the visitor's own); `meta/desinstalar`; `revisiones`; `estiloCambios.estado: revertido`; deleting and restoring `sinAsignar/{id}` (through `guardar()`); `pedidos`; `data/users/{viewerId}/ui`.
- A `cancelado` outbox item is final: "Deshacer" exists only in the 5-second toast and gives a new `aprobadoEn`, so the margin starts again.
- Undo of a `historial` entry: revert `estadoAnterior` in the db at once **and** set `deshacerPedido` when it has `externo`.
- Never: `marcas`, `vueltas`, `permisos` states, `loop/estado` beyond `liberarPedido`, `loop/vigia`, `colaSalida.verificadoEn`, or anything outside the artifact.
- **A failed write** (`invalid_argument`, a document over 256 KiB, a refused write) fails only that action: say so in one line, keep the input in `ui.sinGuardar`, and for size point to Espacio. The page goes read-only only when it can't write at all (offline, no permission, newer schema).
