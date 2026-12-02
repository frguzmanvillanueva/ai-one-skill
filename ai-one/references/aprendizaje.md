# Learning: rules, writing style, "¿Está sirviendo?"

Ai-One learns from what the user does, but never silently: every rule is visible and editable, every style change is reversible, and the numbers say when they are estimates.

## Rules (`reglas/{id}`)

A rule changes how cards are built: `ignorar` (don't propose from this sender, chat or topic), `destino` (this kind of thing goes to project X), `prioridad`, `ordenar` (an organize-only action), `confiar` (a sender the user freed from "sospechoso" twice: still data, just not flagged for addressing an assistant).

- **Proposed by the skill** (`autor: skill`, `estado: propuesta`): as a `regla` point, after 3 similar discards with the same reason, or after repeated corrections of the same destination. The user accepts it on the card ("Aceptar regla propuesta") → `activa`. Never activate a rule the user didn't accept.
- **Written by the user** (in Ajustes → Reglas, or "Crear regla: ignorar esto" on a card): active at once (counts as approved), with "Deshacer".
- In Ajustes the user sees each rule's plain text, what it applies to, where it came from (link to the card) and since when, plus pending proposals; they can edit, pause or delete it. Deleting keeps it with `estado: borrada` (history) and "Deshacer borrado".
- Applying: the reading subagents get the active `ignorar` rules and report how many items each filtered (`descartadosPorRegla`); `destino` and `prioridad` rules shape the cards; `ordenar` rules apply alone only under `aprobaciones: ordenar-solo` (inbox.md section 6). Raise `aplicaciones` and `ultimaAplicacion`.
- Two rules that contradict each other → mark both `conflictoCon` and ask the user on a card; until then, neither filters.
- Rules never touch exclusions (those are privacy, not preference) and never allow anything to leave without approval.

## Writing-style guide (`estilo/guia`, `estiloCambios`)

How the user writes, in Markdown, with a section per language (`porIdioma`), learned from the source the user chose at install (their sent mail, for example) and from their corrections to drafts.

- Create it when the user agrees (install step 7 or later in Ajustes). Until there are a few corrections, the page says "aprendiendo".
- After a round where the user edited a draft before approving (`colaSalida` text vs. the draft), extract what changed in style (greeting, length, tone, sign-off) and update the guide **directly**: each change is "aplicado, revisable", recorded in `estiloCambios` with `antes`, `despues` and the draft it came from. The page offers "Revertir" with one tap.
- The user can edit the guide by hand (it wins). "Pedir un resumen" and "Discutir un cambio" need a conversation: the page copies a ready message and opens claude.ai; if the loop is scheduled, it can also leave it as a delegation and the summary arrives as a card (`resumenPedido`).
- Use the guide for every draft, in the language of `ajustes.idiomaEscritura` for that person or project. Text already written is never translated.

## "¿Está sirviendo?" (`metricas/{semana}`)

The first round of each week writes the previous week: points proposed, approved, discarded, corrected; approval rate; median time from card to decision; corrections in drafts; rounds; usage (tokens and percentages, with `estimado` where there's no real data).

- First week or few data → `pocosDatos: true`; the page says "pocos datos aún" instead of a trend.
- When numbers get worse, add `sugerencias` in plain words ("Descartas la mitad de lo que viene de Slack · ¿crear una regla?", "Gastas 40 % de la semana · ¿bajar la frecuencia?"). Suggestions are links to the relevant setting, never automatic changes.
- The panel shows "estimado" next to every usage number from Cowork or claude.ai.
