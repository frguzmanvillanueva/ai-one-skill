# Environments

Ai-One runs in four places: Claude Code, Cowork, claude.ai chat, and cloud scheduled tasks (`nube`). They differ in what they can do, and **permissions never carry over between them**: a connector approved in Claude Code is not approved in Cowork, and vice versa. Facts below were checked against official docs on 2026-12-01; where docs were silent, it says so, and the skill must probe instead of assuming.

## Detecting where you are

1. **Claude Code**: a shell tool exists and `CLAUDECODE=1` is set in its environment (`echo $CLAUDECODE` / `$env:CLAUDECODE`). The desktop app's Code tab also exposes session tools such as `get_usage` and scheduled-task tools.
2. **Cowork**: no `CLAUDECODE`, but you have a file system and scheduled-task tools from the Claude desktop app. No documented signal: infer it from the tools.
3. **claude.ai chat**: no shell and no scheduled-task tools you can call. Skills run with code execution if the user enabled it.
4. **Cloud scheduled task** (`nube`): the run was started by a schedule, its prompt says so (`ai-one vuelta` / `ai-one vigía` plus the artifact link), and nobody is there to answer.

If the signals disagree, ask the user in one line ("¿Estás en Claude Code, Cowork o claude.ai?"). Save the answer in `loop/estado.entorno` for the current run only; next session, detect again.

## What each one can do

| | Claude Code (desktop or CLI) | Cowork | claude.ai chat |
|---|---|---|---|
| Scheduled rounds | Desktop scheduled tasks: **only while the app is open and the computer awake**; under 1 h allowed. Cloud routines: minimum 1 h. `/loop` only inside a live session (expires in 30 days) | **Hourly at most**; cloud tasks run with the computer asleep; folder-bound tasks need the computer awake | Scheduled tasks run in the cloud ("new Claude experience", paid plans), hourly at most |
| Recommended for the loop | **Yes** (15–30 min, loop.md "Frequency") | Yes, at 1 h | Manual, or cloud scheduled tasks |
| Watcher (vigía) | Via a cloud routine | Yes (cloud task) | Yes (cloud task) |
| Subagents (one per source) | Yes (Agent tool) | Yes | No: read sources one by one |
| Pre-approve connector tools | Yes: `.claude/settings.json` `permissions.allow` | Per-connector setting in the app ("Always allow"); docs warn a task may wait or skip a tool set to ask; reports say it may not persist. **Test it** | Not documented. **Test it** |
| Read real usage % | `get_usage` tool in the desktop app; statusline JSON in the CLI (Pro/Max) | No: estimate | No: estimate |
| Shell / Git | Yes | Limited to its sandbox: probe | No |
| Skill available to scheduled cloud runs | Only if the skill is also uploaded to the claude.ai account (ZIP). Local `~/.claude/skills` is not seen by cloud runs | Uses skills enabled on the claude.ai account | Same |
| List or pin artifacts | Probe `Artifact list` | **Unverified**: fallback "pega el enlace" | **Unverified**: fallback "pega el enlace" |

## Consequences the skill must act on

- **The loop runs in one place only**, chosen at install (`meta/app.dondeCorreLoop`). Opening Ai-One elsewhere makes that environment a viewer and a chat helper: it may run a round only after its own permission check, and it takes the round lock (`loop/estado`) like any other run.
- **Moving the loop** (or going from manual to scheduled) is a 4-step assistant, done in the chat of the new environment: (1) is the skill there? if not, upload the ZIP; (2) test permissions there; (3) create the task and run the test round; (4) only then turn off the old task, with steps per environment ("Ya la apagué"). Until step 4 the old loop keeps running; the lock prevents two rounds at once. Say the real frequency of the new place. Two active tasks → warn that only one holds the lock and ask to turn one off. Cancelling leaves everything as it was.
- **Test run inside the scheduled task**: no documented way for a task to trigger itself. Create the task, then use the platform's "Run now" (Claude Code: run it from the scheduled tasks list or `/schedule run`; Cowork: "Run on demand"); if you can't trigger it, ask the user and show where. That run writes `loop/estado.tipo = "prueba"` and a `vueltas` entry with its permission results. Only when you read those back is scheduling green; until then `sin-probar`. Wait up to 10 minutes.
- **Skills don't sync.** If the loop or the watcher runs in Cowork or the cloud, the user must upload the ZIP to claude.ai too (README). Check before choosing: if the scheduled test run never writes back, the likeliest cause is "skill not found" there. After an update, each environment needs the new version (operacion.md "Updating").
- **Unattended permission prompts block.** A connector that asks for approval on each call stalls a scheduled round (or the round finishes without that tool). That is why install asks for "always allow" on the exact tools the loop uses, and why the test run is mandatory.
- **The delay alarm depends on the environment** (loop.md section 1): Claude Code Desktop needs the app open, so a red pill there usually means the computer was off; Cowork and cloud run at most hourly, so their alarm is wider.
- **Only a skill run can send** (mail, chat, push). The page can only show its band, its bell and its title count. That's why problem notices and the heartbeat come from the watcher.
- **Deep links** to a card (`#t-…`) depend on the artifact accepting a URL anchor: verify; fallback in loop.md section 9.
- **Sharing**: the artifact tool can't change who sees an artifact. Mirrors are published private and shared by hand (moc.md "Mirrors"). Which share-link types claude.ai offers is to be verified; say what you find in the mirror screen.
- **Usage limits**: only Claude Code desktop reports real percentages. Elsewhere, estimate from round duration and the number of items read, and say "estimado" next to every number.
