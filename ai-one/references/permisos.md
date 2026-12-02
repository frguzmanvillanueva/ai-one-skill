# Permissions

Priority one. The rule: **test for real, without side effects, before relying on anything** — and keep testing, because permissions expire, get revoked, or simply don't exist in the environment you're in now.

## Contents
1. What Ai-One asks for (the minimum)
2. The real test for each access
3. The list the user sees
4. Several accounts, shared access, "no" answers
5. Unattended runs: "always allow"
6. Re-checking on every round
7. Classifying failures (expired, lost, usage limit)
8. Permission log, new versions, uninstall

## 1. The minimum

| Access | `tipo` | Essential? | Why (tell the user in one line) | If not given |
|---|---|---|---|---|
| Read each source the user chooses (mail, chat, calendar, tasks, drive) | `leer` | At least one | To find what's new and propose cards | That source is skipped; the panel shows it as "no se usará" |
| Write the personal artifact | `escribir-artefacto` | **Yes** | It is the inbox and the home of the MoCs | Ai-One cannot work; stop and explain |
| Create calendar events | `crear-eventos` | No | Approved points with a time go to the calendar | Points with a time stay in the MoC with a "add it yourself" note |
| Send (mail or chat) | `enviar` | No | Notices and messages you approve | Ai-One leaves the draft ready to copy |
| Task manager write | `tareas` | No | Mirror tasks to the manager you already use | Tasks live only in the artifact |
| Scheduled tasks | `tareas-programadas` | No | Rounds without you asking | Manual mode: a round runs when you talk to Claude |
| Git (local or GitHub) | `git` | No (recommended) | Backup and the Obsidian-ready Markdown copy | Warn once that the artifact is not a backup; offer a downloadable backup |

Ask only for these. Never ask for broader access "just in case".

## 2. The real test (no side effects)

Run each test with the exact tool the loop will use, so an approval prompt shows up now and not at 3 a.m. Write the result to `permisos/{cuenta}.{tipo}` (e.g. `gmail-personal.enviar`) right after each test.

- **Read a source**: the smallest real read (one message header, one calendar list, one chat list entry, one task). Never read message bodies during the test, and never from excluded accounts.
- **Write the artifact**: `set` `meta/sonda` `{probadoEn}`, read it back, `delete` it. All three must succeed.
- **Create events**: create a 5-minute event tomorrow at 03:00 in the user's own primary calendar, no guests, no reminders, title `[Ai-One] prueba · se borra`, then delete it. If the delete fails, tell the user immediately with the event's link.
- **Send**: create a *draft* addressed to the user's own address with subject `[Ai-One] prueba · se borra`, then delete the draft. Never send as a test. Mark it `verde` with `error: null` and the note "probado con borrador": a real send is always behind approval anyway. If the connector has no draft tool (some chat connectors), mark it `sin-probar` and explain that the first approved send is the test.
- **Task manager**: create a task `[Ai-One] prueba · se borra` in its inbox, then delete it.
- **Scheduled tasks**: the tool exists → create the task → run it now → the run itself writes `loop/estado.tipo = "prueba"` and re-tests every access it will use. Green only when you read that back. See entornos.md "Test run inside the scheduled task".
- **Git**: `git ls-remote <repo>` and `git push --dry-run` from the backup folder. For GitHub, confirm the repo is **private** (`gh repo view --json visibility` or the API). A public backup repo is red: backups contain quotes from the user's messages.

If a test needs an approval click, explain what the click is for before it appears.

## 3. The list the user sees

Show it in chat during install and keep it in the artifact. One line per access and account:

```
🟢 Gmail · personal — leer: para encontrar lo nuevo. Probado 09:12.
🔴 Gmail · trabajo — leer: la conexión pide volver a entrar. Arreglo: Ajustes → Conectores → Gmail → Reconectar (enlace).
⚪ Slack — no se usará (no está conectado). Si lo conectas, lo pruebo en la siguiente vuelta.
🟡 Tareas programadas — sin probar: falta la vuelta de prueba.
```

Colors: 🟢 `verde`, 🔴 `rojo`/`vencido`, 🟠 `limite-uso` (temporary), 🟡 `sin-probar`, ⚪ `no-se-usa`. Every red line says how to fix it in the user's environment. **The loop does not start until the essentials are green**: at least one read source and the artifact write.

## 4. Several accounts, shared access, "no"

- **One document, one test per account.** Two Gmail accounts are `gmail-personal` and `gmail-trabajo`, tested separately, shown separately. Ask the user to name each account.
- **Shared access**: if an account looks like it holds other people's data (a Workspace domain mailbox with delegated or group addresses, shared drives, a team Slack), set `compartido: true`, tell the user plainly ("este buzón tiene correos de tu equipo") and suggest excluding it or limiting it to messages addressed to them. Their call.
- **The user says no**: record `negado` in the log, set the access to `no-se-usa`, and keep going without that part. Never ask again in the same session; offer it again only when it would unblock something the user asked for.

## 5. Unattended runs: "always allow"

Scheduled rounds have nobody to click "Allow". Any tool that asks every time will stall or be skipped.

- **Claude Code**: propose adding the exact tools the loop uses to the project's `.claude/settings.json` under `permissions.allow` (e.g. `"mcp__<server>__<tool>"`; take names from your own tool list, never guess). Show the full list, explain the risk in one line ("Claude podrá usar estas herramientas sin preguntarte; solo lectura salvo X"), and apply only after the user says yes. Claude Code may show its own confirmation: never try to get around it. **Do not pre-allow send, share, delete or invite tools**: those stay behind Ai-One's own approval rule.
- **Cowork / claude.ai**: ask the user to set each read connector the loop uses to "Always allow" in the app's connector settings. You cannot do it for them. The scheduled test run is what proves it worked.
- Explain once why broad permissions are risky and that Ai-One's approval rule (golden rule 4) is the safety net for everything that goes out.

## 6. Re-check on every round

At the start of each round (and before any action that depends on an access), re-probe what you will use with the cheapest read. Then:

- Still green → update `ultimaLecturaOk`.
- Temporary failure (`limite-uso`, network, 5xx) → only raise `fallasSeguidas` and keep the mark; no log entry, no points moved, nothing to tell beyond one line. At 3 it becomes a real failure (next bullet).
- Failed (lost, expired, refused, or 3 temporary failures) → set the new state, write `error`, `arreglo`, `enlace`; append to `registroPermisos`; move every point that needs it to `esperando-permiso` with `permisoRequerido` set. The card waits; it doesn't fail or disappear.
- `reprobar: true` (the user pressed "I fixed it") → test that one first, clear the flag. If green, points in `esperando-permiso` for it go back to `nueva` (or `aprobada` if they were approved).
- First time in a new environment → it's a new test, not a re-check: run section 2 for what you'll use there.

## 7. Classifying failures

Don't raise false alarms.

| Signal | State | What to tell the user |
|---|---|---|
| HTTP 429, "rate limit", "usage limit", "try again later", quota messages | `limite-uso` | Nothing urgent: "Gmail limitó las lecturas un rato; reintento en la siguiente vuelta." Retry next round; raise `fallasSeguidas`; red at 3 |
| 401, "unauthorized", "token expired", "reconnect", "re-authenticate" | `vencido` | "La conexión con X venció" + reconnect link (`https://claude.ai/customize/connectors`; in Claude Code CLI, `/mcp` → Re-authenticate) |
| 403, "permission denied", "insufficient scope", tool missing from your tool list | `rojo` | What's missing and how to grant it |
| Tool waits for an approval nobody gives / run ends without using it | `rojo` + note "pide aprobación en cada uso" | How to set "always allow" (section 5) |
| Network errors, 5xx | keep state, count failures | Retry; raise `fallasSeguidas`; at 3, red with "X no responde" |

## 8. Log, new versions, uninstall

- **Log**: every grant, denial, loss and recovery is a `registroPermisos` entry (`cuando, que, para, entorno`). The artifact shows it in Settings.
- **New version needs a new tool**: before activating it, add its `permisos` row as `sin-probar`, test it, and only then use it. Until it's green, the new feature is off.
- **Uninstall**: list what stays active and how to remove each: connector "always allow" settings, `.claude/settings.json` allow rules added by Ai-One, scheduled tasks (name and where), the artifact (delete only if the user asks), the backup repo, the ZIP uploaded to claude.ai.
