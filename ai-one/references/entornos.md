# Environments

Ai-One runs in three places. They differ in what they can do, and **permissions never carry over between them**: a connector approved in Claude Code is not approved in Cowork, and vice versa. Facts below were checked against official docs on 2026-12-01; where docs were silent, it says so, and the skill must probe instead of assuming.

## Detecting where you are

1. **Claude Code**: a shell tool exists and `CLAUDECODE=1` is set in its environment (`echo $CLAUDECODE` / `$env:CLAUDECODE`). The desktop app's Code tab also exposes session tools such as `get_usage` and scheduled-task tools.
2. **Cowork**: no `CLAUDECODE`, but you have a file system and scheduled-task tools from the Claude desktop app. No documented signal: infer it from the tools.
3. **claude.ai chat**: no shell and no scheduled-task tools you can call. Skills run with code execution if the user enabled it.

If the signals disagree, ask the user in one line ("Are you in Claude Code, Cowork or claude.ai?"). Save the answer in `loop/estado.entorno` for the current run only; next session, detect again.

## What each one can do

| | Claude Code (desktop or CLI) | Cowork | claude.ai chat |
|---|---|---|---|
| Scheduled rounds | Desktop scheduled tasks (app open, computer awake; under 1 h allowed). Cloud routines: minimum 1 h. `/loop` only inside a live session (expires in 30 days) | Hourly at most frequent; cloud tasks run with the computer asleep; folder-bound tasks need the computer awake | Scheduled tasks run in Cowork's cloud ("new Claude experience", paid plans) |
| Recommended for the loop | **Yes** (adaptive 15–30 min) | Yes, at 1 h | Manual, or Cowork's scheduled tasks |
| Subagents (one per source) | Yes (Agent tool) | Yes | No: read sources one by one |
| Pre-approve connector tools | Yes: `.claude/settings.json` `permissions.allow` | Per-connector setting in the app ("Always allow"); docs warn a task may wait or skip a tool set to ask; reports say it may not persist. **Test it** | Not documented. **Test it** |
| Read real usage % | `get_usage` tool in the desktop app; statusline JSON in the CLI (Pro/Max) | No: estimate | No: estimate |
| Shell / Git | Yes | Limited to its sandbox: probe | No |
| Skill available to scheduled cloud runs | Only if the skill is also uploaded to the claude.ai account (ZIP). Local `~/.claude/skills` is not seen by cloud runs | Uses skills enabled on the claude.ai account | Same |

## Consequences the skill must act on

- **The loop runs in one place only**, chosen at install. If the user later opens Ai-One elsewhere, that environment is a viewer and a chat helper: it may run a manual round only after its own permission check, and it must take the round lock (`loop/estado`) like any other run.
- **Test run inside the scheduled task**: no documented way for a task to trigger itself. Do this instead: create the task, then use the platform's "Run now" (Claude Code: run the task now from the scheduled tasks list or `/schedule run`; Cowork: "Run on demand"), and have that run write `loop/estado.tipo = "prueba"` plus its permission results. Only when you read those results back is scheduling green. Until then it is `sin-probar`.
- **Skills don't sync.** If the loop runs in Cowork or the cloud, the user must upload the ZIP to claude.ai too (README explains it). Check: if the scheduled test run never writes back, the most likely cause is "skill not found" there.
- **Unattended permission prompts block.** A connector that asks for approval on each call will stall a scheduled round (or the round finishes without that tool). That is why install asks for "always allow" on the exact tools the loop uses, and why the test run is mandatory.
- **Usage limits**: only Claude Code desktop reports real percentages. Elsewhere, estimate from round duration and the number of items read, and say "estimated" next to every number.
