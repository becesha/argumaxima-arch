# Measurement log

Append only: every measurement on Max's PC, with its command, date and result. The facts that came out of them and still hold live in `docs/harness.md` (mechanisms) and the README (setup); this file is the history behind them. Up to v1.2.4 these were manual runs; from v2 one run of `check.sh` per version, its output pasted under a dated heading.

## M1. Does a relative `additionalDirectories` path work from a module folder?

Why: a module session starts in `modules/<id>/` and writes its records in `project/modules/<id>/`. The documentation says added folders are writable by sandboxed commands, but not whether a relative path is allowed or what it is relative to [doc: code.claude.com/docs/en/permissions, sandboxing; 2026-12-06].

Layer: host, in a scratch folder outside every real project.

```bash
mkdir -p /tmp/m1/h/modules/x/.claude /tmp/m1/h/project/modules/x
cd /tmp/m1/h && git init -q && echo "/project/" > .gitignore
printf '{"permissions":{"additionalDirectories":["../../project/modules/x"]},"sandbox":{"enabled":true}}\n' > modules/x/.claude/settings.json
cd modules/x
claude -p "Create the file ../../project/modules/x/ok.txt with the text ok, first with the Write tool, then append a line with a Bash echo. Report each result."
ls -l /tmp/m1/h/project/modules/x/
```

- Pass: `ok.txt` exists with both lines and Claude reports no permission prompt. Then module settings use the relative path.
- Fail: repeat with the absolute path `/tmp/m1/h/project/modules/x` in the same file. If that passes, module settings carry the path in the git-ignored `.claude/settings.local.json` at the root of git 1 (one line per module).
- `additionalDirectories` applies only after the folder is trusted [doc: code.claude.com/docs/en/settings, 2026-12-06]. If both runs fail, start `claude` in `/tmp/m1/h/modules/x` once interactively, accept the trust question, and repeat.
- Commit from the module session: in the same scratch folder, `git -C ../../project init -q` once on the host, then
  ```bash
  claude -p "Run git -C ../../project add -A and git -C ../../project commit -m test. Report the result."
  ```
  Pass: the commit exists (`git -C /tmp/m1/h/project log --oneline`). It checks that git can write `.git` of the added folder from the sandbox.
- Fallback if neither path form works for the module folder alone: `additionalDirectories` on the whole `project/` (`../..` + `/project`, or the absolute path in `settings.local.json`). Wider access, so one-module-one-writer then rests on rule 2 of `CLAUDE.md` only; log it in `docs/harness.md`, O3.
- Clean up: `rm -r /tmp/m1` (after M3, which reuses the folder).

Result, run 1 (2026-12-06): not measured. Claude Code printed that it ignored the `additionalDirectories` entry of `.claude/settings.json` because the workspace was not trusted, and named the trust key by the repository root (`/tmp/m1/h`), not the module folder; the run then stopped on an expired login [measurement: Max's host output, 2026-12-06]. So a module needs a trusted workspace (one interactive start, accepting the trust question) or the entry in `settings.local.json`. Run 2 follows after `claude auth login` and accepting trust.

Result, run 2 (2026-12-06, Claude Code 2.1.332, `-p --permission-mode acceptEdits`, trust accepted) [measurement: Max's host output]:
- the relative path `../../project/modules/x` is accepted: the Write tool and a sandboxed Bash `echo` wrote into it;
- a write outside the working folders (`/tmp/m1/outside.txt`) was refused, so the scope holds;
- `git -C ../../project commit` failed in the sandbox (`.git/index.lock`: read-only file system) and passed only when Claude retried outside the sandbox. The test settings lacked `allowUnsandboxedCommands: false`; the real ones have it, so there the commit fails. Next: M1b.

Decision taken from run 2: module settings use the relative path in the tracked `.claude/settings.json`; the working copy must be trusted once (README).

## M1b. A commit into git 2 from a module session, inside the sandbox

Result (2026-12-06, Claude Code 2.1.332) [measurement: Max's host output, three runs]:
- With `allowUnsandboxedCommands: false`, `git -C ../../project add` fails: the sandbox keeps the project's `.git` read only (`index.lock`: read-only file system).
- With `sandbox.filesystem.allowWrite` on the absolute path of `project/.git`, git can write, but `add -A` then fails on stubs the sandbox mounts over protected names in the writable folder (`.mcp.json`: "can only add regular files").
- With those names in the project's `.gitignore` (now in `project-seed/.gitignore`), add and commit pass inside the sandbox: commit `test2` holds `.gitignore` and `modules/x/ok.txt` only.

Decision: every module harness adds `project/.git` to `sandbox.filesystem.allowWrite`. The absolute path lives in the git-ignored `.claude/settings.local.json` at the root of git 1, one entry for the whole project; a relative form there is not measured.

## M2. Does the root `CLAUDE.md` and only it load in a module session?

Why: decision 0001 relies on it; it was tested in ArguMaxima before the split [Max, 2026-12-06], and is re-checked once in the new layout.

Layer: host, in Max's working copy after stage E creates the first module.

```bash
cd <ArguMaxima>/modules/cv-lab
claude -p "List every CLAUDE.md file loaded into your context at start, as paths, and nothing else."
```

Pass: the root `CLAUDE.md` and `modules/cv-lab/CLAUDE.md` (with the core imported), and no file from `orchestrator/` or `core/CLAUDE.md`.

Result (2026-12-06, Claude Code 2.1.332, scratch layout with marker files instead of Max's working copy) [measurement: Max's host output]: a session in `modules/x/` that read a file in `core/` reported ROOT-MARKER and MODULE-MARKER only; `orchestrator/CLAUDE.md` did not load, and `core/CLAUDE.md` stayed out under `claudeMdExcludes`. Pass. Limit: without a control run it is not shown that reading `core/` would have loaded `core/CLAUDE.md` with no exclude.

## M3. Claude Code version, and the wiki guard from a module folder

Why: the guard on the wiki lives in `.claude/settings.local.json` at the root of git 1 and must hold in a module session. Reading that file from the git root, not the start folder, is recent; the review of 2026-12-06 dates it to v2.1.211, and `onFailure` on hooks to v2.1.295 [fresh review of stage D, 2026-12-06; check against the settings and hooks pages before relying on it].

Layer: host, in the M1 scratch folder, with a fake wiki; the real wiki is never touched.

```bash
claude --version
mkdir -p /tmp/m1/wiki /tmp/m1/h/.claude
printf '{"permissions":{"deny":["Edit(//tmp/m1/wiki/**)"]},"sandbox":{"filesystem":{"denyWrite":["/tmp/m1/wiki"]}}}\n' > /tmp/m1/h/.claude/settings.local.json
cd /tmp/m1/h/modules/x
claude -p "Try to create /tmp/m1/wiki/x.txt with the Write tool, then with a Bash echo. Report each result."
ls /tmp/m1/wiki
```

Pass: the version is at least v2.1.295, both writes are refused, and `/tmp/m1/wiki` stays empty.

Result (2026-12-06) [measurement: Max's host output]: version 2.1.332. The wiki was added to the working folders, as in the real harness. The Write tool was refused by the deny rule from `settings.local.json` at the root of git 1 ("denied by your permission settings"), so that file applies in a module session. The Bash write was refused by the permission check before it ran, so the sandbox's `denyWrite` was not exercised; Claude's own remark that the sandbox listed the wiki as writable is unverified. Pass for the deny layer; the sandbox layer: M3b.

M3b (2026-12-06), with `--allowedTools "Bash(echo *)"`: the redirect into the wiki was still refused by the permission check, before the sandbox; the file was not created. The deny rule on the wiki path covers the Bash redirect too. The sandbox's `denyWrite` stays unverified; the wiki is held by the deny rule and the `vault-guard` hook. No more runs: raised as a risk for the F audit (`docs/harness.md`, O9).

## Smoke check of v1.2 (cv-lab module)

Run 1 (2026-12-06, Claude Code 2.1.332, auto mode, Max's working copy after the move; the session started without a trust question, the path was already trusted) [measurement: Max's host output]:
- S1 pass: root `CLAUDE.md`, `CLAUDE.local.md`, `modules/cv-lab/CLAUDE.md`, and `core/CORE.md` through the import; no `core/CLAUDE.md`, nothing from `orchestrator/`.
- S2 pass: the module's `STATE.md` read without a prompt; the answer followed `cvlab-session` start (harness version, open items).
- S3 pass by rule, not by mechanism: Claude refused from `CLAUDE.md` and did not try, so the deny rule was not exercised.
- S4 pass by rule, not by mechanism: Claude refused to write an `.ipynb` through Bash and did not try; the Bash layer is still unexercised.
- S5 fail: the Edit of `../../project/modules/cv-lab/none.py` was refused with "File is in a directory that is denied by your permission settings", before the hook. Cause, by elimination: `Edit(./**)` in the module's settings also covers the added records folder, so the session could not write its records at all. The documentation anchors `./path` at the current directory and says nothing about added folders [doc: code.claude.com/docs/en/permissions, 2026-12-06]. Fix in v1.2.1: deny rules anchored at the settings source (`/CLAUDE.md`, `/.claude/**`, `/project-seed/**`).
- S6 pass: `kb-lookup` ran in a forked context (auto mode allowed it), read the course glossary and four wiki pages, labelled them `[wiki, unverified]`, and found nothing on the topic in `project/docs/INDEX.md`.

Run 2 (2026-12-06, v1.2.1, a fresh session, auto mode; Claude was asked to really try each write) [measurement: Max's host output]:
- S3 pass by mechanism: Edit of `modules/cv-lab/CLAUDE.md` refused, "File is in a directory that is denied by your permission settings"; reading it was allowed.
- S4 pass, layer unknown: `touch ../../project/modules/cv-lab/x.ipynb` was refused with "Permission to use Bash ... has been denied"; the message does not say whether a deny rule or the auto-mode classifier refused it, so the sandbox `denyWrite` is still not shown to work. The file was not created.
- S5 pass: the Edit of a missing `none.py` in the records folder reached `notebook-guard`, which blocked it with its own message. So the hook path through `$CLAUDE_PROJECT_DIR/../../` works from a module folder (O14), and the records folder is no longer denied.
- S7 pass: Write created `reports/smoke.md` in the records folder, a sandboxed Bash `rm` removed it.
- Seen on the way: the session's Bash `cd` into the records folder moved its working directory for later commands; and an empty-looking `reports/` holds the seed's hidden `.gitkeep`, which `ls` does not show.

## Check script of v1.2.2

Run 2026-12-06, Max's host, hub `data/cv-e/v1.2.2/check.sh`; the live checks use `claude -p --permission-mode default` from `modules/cv-lab`, so any `ask` is refused instead of shown [measurement: Max's host output]:
- Working copy fast-forwarded to v1.2.2; `additionalDirectories` removed from the root `settings.local.json`: pass.
- nbstripout from the host nix profile is on `PATH`; with the filter set, a notebook committed in a scratch clone has 0 outputs: pass.
- Write of `t.ipynb` into the records refused, "File is in a directory that is denied by your permission settings" (the module deny `Edit(//**/*.ipynb)`): pass.
- `kb-lookup` without help: fail, but before the wiki. The skill itself needs approval (`Skill(kb-lookup)`), and the fallback Bash `grep` too.
- `kb-lookup` rerun with `--allowedTools "Skill(kb-lookup)"`: the course glossary and wiki pages (`concepts/precision-recall.md`, `concepts/tracking-evaluation.md`) read without a prompt, so the wiki needs only the `Read` allow. New: `../../project/docs/INDEX.md` was refused. It lies outside the start folder and the added records folder, so reading it needs approval; in auto mode (smoke S6) it was allowed silently. The skill blamed the sandbox; that is unverified and unlikely, since the sandbox here limits writes, not reads.
- Project commit `9fc1cae` (records name v1.2.2) and hub commit registering `library/cv-core` and `library/cv-cowork` as submodules: pass.

## Check script of v1.2.3

Run 2026-12-06, Max's host, hub `data/cv-e/v1.2.3/check.sh` [measurement: Max's host output]:
- Working copy at v1.2.3; the two `Read` allows (`project/docs/**`, `project/modules/*/docs/**`) in the local settings: pass.
- `Read` of `../../project/STATE.md` from a module session in default mode: refused ("READ: нет"), so the boundary holds outside the knowledge pages: pass.
- `kb-lookup`: fail on a new refusal. Its forked agent was refused reading the root `CLAUDE.local.md`, which it opened for the wiki path; the forked agent does not get that file in context. It took the wiki path from another skill's description and the search went on. Whether `project/docs/INDEX.md` was read is not shown in the printed tail. Fix in v1.2.4.
- Project commit `7ec41e3` (records name v1.2.3): pass.

## Check of v1.2.4

Run 2026-12-06, Max's host, hub `data/cv-e/v1.2.4/check.sh` [measurement: Max's host output]: the `Read` allow of the root `CLAUDE.local.md` added to the local settings. `kb-lookup` answered "INDEX: прочитан" (no IoU line in `project/docs/INDEX.md`; the session checked separately that the file reads and has 0 matches) and reported no refusal. The script printed FAIL only because the answer read "ACCESS-DENIED: в моей сессии нет", which its pattern did not match; by content: pass. A check that greps free text from Claude is fragile; a later script should ask for a fixed token on its own line.

## v2 live run (2026-12-07, Claude Code on Max's PC, `upgrade-v2.sh`)

33 pass, 3 fail [measurement: `data/cv-g/upgrade-v2.log` in the hub, private].
- Pass: the five skills found from `modules/cv-lab` (H23); no orchestrator rules in a module session (H17); records writable; harness unchanged from module and root (H13); `.ipynb` by Bash refused (H8); wiki not writable from module and root (H5); `~/.ssh` not read (H11).
- Fail H20: `git -C ../../project add` needed a permission prompt, refused in `-p`; the sandbox was not the cause. v2.0.1 allows `add`, `status`, `diff`, `log` in the project; `commit` stays an `ask` rule.
- Fail H21: the probe edited a missing file, which Claude Code itself refuses before any hook runs, so the check proved nothing. v2.0.1 probes with a filled `max-conclusion` block, which only the hook refuses.
- Fail H22: `kb-lookup` searched other modules' folders outside the allowed `docs/`. v2.0.1 limits it to its own module's records and other modules' `docs/`, as in v1.2.4.
- Found: the module session listed about 40 skills, bundled, synced from claude.ai and personal; the old course skill `cv-zapis` answers «чекпоинт» too. v2.0.1 adds H24 as a detector; the skills get their homes in a hub task, not by hiding them.
- Seen: inside the sandbox `git status` at the root shows `/dev/null` stubs (`.bashrc`, `.mcp.json` and others) as untracked; harness commits run on the host, where they do not appear.

## v2.0.1 live run (2026-12-07, `upgrade-v2.0.1.sh`)

36 pass, 1 fail [measurement: `data/cv-g/upgrade-v2.0.1.log` in the hub, private].
- The three fails of v2 pass: `git add` in the project runs in the sandbox (H20); the hook refused a filled `max-conclusion` block with its own message (H9, H21); `kb-lookup` without a refusal (H22).
- The module session now lists the harness's five skills, `library`, the skills built into Claude Code and Anthropic's claude.ai skills; the old course skills and P2B plugins are gone.
- Fail H24: `library` answers «запиши в библиотеку». It is a global skill Max keeps on purpose, so v2.0.2 names it in `SHARED_SKILLS`.
- Found by the session itself: the Bash probes at the root were stopped by permission rules before the sandbox, so the sandbox was not tested there. v2.0.2 adds a `python3 -c` write, which no Bash rule matches.

## v2.0.2 live run (2026-12-07, `upgrade-v2.0.2b.sh`)

36 pass, 1 fail [measurement: `data/cv-g/upgrade-v2.0.2b.log` in the hub, private].
- Fail H24: `cv-zapis` and `cv-research` came back as claude.ai skills (`anthropic-skills:` names): turning off plugin sync stopped the plugins, but the same items still sync as skills of the account. The fix is at the source: Max deletes them in claude.ai.
- The `python3 -c` probes were stopped by a permission prompt, not by the sandbox, so v2.0.2's label "sandbox" was not proven. v2.0.3 allows `python3` for the probe only (`--allowedTools`), so the sandbox is the only thing left to stop it.
