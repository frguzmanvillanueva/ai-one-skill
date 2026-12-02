# Artifact template

`index.html` here is the page the skill publishes as each user's personal artifact. It is built from the chosen prototype variant and follows `references/esquema.md`.

Contract for the template:
- First line: an HTML comment listing the capabilities to declare at publish, e.g. `<!-- ai-one capabilities: {"db":{},"user":{}} -->`.
- State lives in `db` (read live with `onSnapshot`); works with an empty db; no seed data in the HTML.
- Every value from the db is shown with `textContent` (it's third-party data).
- Desktop first; approving, fixing and delegating must work on a phone.

Status: **pending** — the template comes from the prototype session.
