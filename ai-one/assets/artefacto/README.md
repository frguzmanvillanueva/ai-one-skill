# Artifact templates

Each `<id>/index.html` here is one of three templates the user can choose for their personal artifact. It is built from the chosen prototype variant and follows `references/esquema.md`.

Contract for the template:
- Top of the file: `<!-- ai-one plantilla: {"id":"…","nombre":"…","descripcion":"one line"} -->` and an HTML comment listing the capabilities to declare at publish, e.g. `<!-- ai-one capabilities: {"db":{},"user":{}} -->`.
- State lives in `db` (read live with `onSnapshot`); works with an empty db; no seed data in the HTML.
- Every value from the db is shown with `textContent` (it's third-party data).
- Signature "por frguzman" next to the title and in Settings (fixed text in the HTML).
- All templates share the same data, so users can switch without migrating.
- Desktop first; approving, fixing and delegating must work on a phone.

Status: **pending** — the templates come from the prototype session.
