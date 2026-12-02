# Artifact templates

Each `<id>/index.html` here is one of three templates the user can choose for their personal artifact. It is built from the chosen prototype variant and follows `references/esquema.md`.

Contract for the template:
- Top of the file: `<!-- ai-one plantilla: {"id":"…","nombre":"…","descripcion":"one line"} -->` and an HTML comment listing the capabilities to declare at publish, e.g. `<!-- ai-one capabilities: {"db":{},"user":{}} -->`.
- State lives in `db` (read live with `onSnapshot`); works with an empty db; no seed data in the HTML.
- Every value from the db is shown with `textContent` (it's third-party data).
- Signature "por frguzman" next to the title and in Settings (fixed text in the HTML).
- All templates share the same data, so users can switch without migrating.
- A guided tour per page on first visit, with that page's preferences to confirm or change, and "Saltar por ahora" / "No volver a mostrar" (references/instalacion.md "Page tours"; state in `data/users/{id}/ui.tours`).
- "En tu cancha": collapsible summary above the inbox plus its own tab, with "En cancha de otros" beside it. The inbox is grouped in sections by project; other views (person, source, date) only reorder.
- Desktop first; approving, fixing and delegating must work on a phone.
- Personas: a list (search, filter by relationship and project) and a wiki page per person: ficha, projects with their role, "Entre ustedes" (what each owes the other), datos with source, the user's notes, and a timeline (moc.md "People"). Names link to their page everywhere.
- Mi cancha rows: Hecho (optional note and link), Ver detalle (sources, notes, history), Delegar a Ai-One (goal + borrador/resultado; row shows "esperando borrador"). Draft cards add "Pedir cambios". A notifications button reads `avisos`: warnings first and prominent, then the day's `ok` smaller; badge = unseen warnings. The project page shows a timeline from `historial` filtered by `mocId`.

Status: **pending** — the templates come from the prototype session.
