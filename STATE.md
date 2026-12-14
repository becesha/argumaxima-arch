# State of the harness

The development of this harness: version, what is open, what is next. Written by the architect while building a version; rewritten whole. The state of the project lives in `project/STATE.md`. Last update: 2026-12-13 (v2.1.6).

## Where we are

v2, 2026-12-07, built from v1.2.4 on Max's request: the same capabilities with fewer moving parts.
- cv-core is merged in: its rules are in `CLAUDE.md` and `modules/cv-lab/CLAUDE.md`, its skills, hook and templates live once at the root, its 13 decisions are condensed in `docs/design.md`. Its repository goes to the hub's history at tag `v0.2.4`.
- Shared skills are found from module folders through the parent search; no copies, no drift check.
- Secret-file read denies moved to Max's user settings (`docs/user-settings.json`).
- The `vault-guard` hook and the sandbox `denyWrite` on the wiki are gone: the wiki is outside every working folder, so the sandbox cannot write it, and an `Edit` deny covers the file tools.
- Harness feedback moved into the project records (`docs/harness-feedback.md`), so no harness file is writable from a session; root sessions deny every tracked harness file.
- The orchestrator layer is `orchestrator/instructions.md` and `orchestrator/templates.md`.
- Russian mirror only for the README (dropped in v2.1.5, hub ADR 0008).
- `check.sh` replaces the manual smoke tests.

v2 live run 2026-12-07: 33 pass, 3 fail (`docs/log.md`). v2.0.1 (2026-12-07): the three fixed, H24 added, global skills moved to their homes; live run 36 of 37. v2.0.2: H24 knows shared global skills; live run 36 of 37. v2.0.3: the sandbox probe runs with python3 allowed, so only the sandbox can stop it; waits for Max's host run.

v2.1.0, 2026-12-12: the module `cpp-lab`, C++ for the edge board. Tagged and installed by Max; live check 52 pass, 0 fail (hub records, private), incl. the sandbox stopping Bash writes to each module's own `CLAUDE.md`. Built through plan, threat model, form check, prompt audit (Max's `/doctor prompt-audit` and a manual one) and a fresh review (hub records, private). Harness requests: root rule 8, `templates/harness-request.md`.

v2.1.1, 2026-12-12: a SessionStart hook loads the cpp-lab flake into every session (Max learns in the desktop app's Code tab). Tagged; live check 52 pass, 1 fail: the H28 probe `command -v g++` needed approval in `claude -p`, while the hook reported g++ 16.2.0. Max's first desktop session found that cmake did not see GoogleTest and filed HR-001 (`project/modules/cpp-lab/docs/harness-requests/HR-001-cmake-finds-gtest/`).

v2.1.2, 2026-12-12: HR-001 applied wider than asked (every `NIX_*`/`NIXPKGS_*` variable, host build variables dropped, as the request's side note suggested); build tools (`g++`, `cmake`, `ctest`, `ninja`, `clang-tidy`, `clang-format`, `cppcheck`, `command -v`) are `allow` rules in cpp-lab, inside the sandbox; `check.sh` builds a GoogleTest project with only the hook's environment. Known, left as is: a Bash `>>` into the harness from a module is an `ask`, the sandbox holds it. Installed by Max; live check 54 pass, 0 fail.

v2.1.3, 2026-12-13: licenses for the public copy (Apache-2.0 for code, CC BY 4.0 for texts); the privacy check in `check.sh` no longer names the wiki folder. v2.1.4, 2026-12-13: this file brought up to date, without paths to private hub records. Max's commands accepted in Russian, English and Ukrainian (`docs/commands.md`, imported by the root `CLAUDE.md`). v2.1.5, 2026-12-13: no Russian mirrors (hub ADR 0008): `README.ru.md` removed, `check.sh` checks every Markdown file for em dashes. The hub exports tagged versions one way to the public repository `argumaxima-arch`.

v2.1.6, 2026-12-13: HR-002. In cpp-lab Max works in a distrobox ubuntu:24.04 container set up like `cvpro` (`<CPPBOX>` in `CLAUDE.local.md`), installs tools there himself and follows course steps as written; Claude keeps the Nix shell for its checks; a library may also come from `REC/third_party/<name>` at a tag. The route of an unsandboxed `podman exec` from the session was measured and dropped (`docs/cpp-lab-brief.md`).

## Open

- A real thread started from the Claude project (since v1.1).
- `docs/brief.md`, open questions.

## Next

T1, the first real task in `cv-lab` (hub plan); Max's first real work in `cpp-lab`.

## Rejected, do not suggest again

- The project by reference outside the harness; orchestrator rules in the root `CLAUDE.md`; cloud threads for writing work (`docs/design.md`).
- A local plugin for the shared skills (`docs/design.md`, "One home for shared rules").
