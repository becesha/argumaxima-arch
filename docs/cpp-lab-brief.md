# Module cpp-lab: brief

The project layer of the module `cpp-lab`, added in harness v2.1 (stage S1, 2026-12-12). It follows `docs/brief.md`, which covers the harness as a whole; this page holds only what is special to the module. Labels: `[Max]` his words, `[doc: …]` a source, `[measurement: …]` measured on his PC, `[Claude]` our interpretation.

## Goal

Max learns C++ for the edge board, then writes real C++ for it: first on the PC, then on the board's Linux side, then on its microcontroller [Max, 2026-12-12]. The module serves the synthetic-data pipeline: models trained on mixed data are checked on the board (`project/docs/vision.md`) [Max]. It joins the `edge` module, which owns the board tests (`edge-run/1`).

## Why

A course of 5 self-study lessons and 1 practice is coming [Max, 2026-12-12]; the board needs C++ that Max understands, not code he cannot debug. An Anthropic trial found that developers who learned a new library with AI help scored lower on a quiz (50% against 67%), most of all on debugging, with no clear time gain; those who asked questions instead of asking for code kept their understanding [paper: Shen, Tamkin, arXiv 2601.20245, 2026]. Earlier mentoring with Claude showed the same: when Claude wrote the code, unexplained parts piled up [Claude, from the hub's pilot notes].

So the default is the opposite of a demo: Max writes, Claude asks (mode B of the root `CLAUDE.md`) [Max, 2026-12-12].

## For whom

Max only. A public version is a later task.

## What success looks like

The acceptance criteria C1 to C10 agreed with Max on 2026-12-12 (`docs/acceptance.md`, rows added in S3). In short: the module starts and finds the root skills; Claude teaches in mode B; a C++ fact is settled by the compiler, a test or an analyzer; a practice task is done when its tests pass; the harness and the board stay out of the agent's reach; the module `CLAUDE.md` stays short.

## Out of scope

- The board itself: flashing, eMMC, board network, Linux images. Max does these by hand.
- The `edge` module's records and its `result.json` contract.
- Course content: the module reads it, never writes or rewrites it.
- Python on the board's Linux side and App Lab Bricks.

## Context

**Two C++ worlds on one board.** VENTUNO Q has a Qualcomm QCS8275 running Linux (apps in Python or C++, models on the NPU) and an STM32H5F5 microcontroller running sketches on Zephyr; Bridge is an RPC layer between them; Arduino App Lab builds and deploys Apps over USB-C or the local network [doc: docs.arduino.cc/tutorials/ventuno-q/user-manual, 2026-12-12]. Linux C++ is ordinary C++ with CMake; MCU C++ avoids the heap and keeps hard timing [Claude]. The learning order follows the board: PC, board Linux, MCU [Max].

**Environment.** The host is NixOS without a global C++ toolchain. The module uses a Nix dev shell (`flake.nix` and `flake.lock` in `project/modules/cpp-lab/`), chosen by Max on 2026-12-12. Max learns in the Code tab of the Claude desktop app [Max, 2026-12-12], so a SessionStart hook loads the shell into each session (v2.1.1); Claude cannot start it from Bash, since the sandbox cannot reach the Nix daemon. A session must be Local on `modules/cpp-lab` of the working copy: a worktree or cloud session has no `project/`, and the hook says so. Inside it, Claude built and ran a CMake test in the sandbox; g++ 16.2, cmake 4.5, clang-tidy 21.1, cppcheck 2.22, gdb 17.2 [measurement: trial flake, 2026-12-12]. The CV container is not used here. v2.1.6 (HR-002, 2026-12-13): Max's own environment moved to a distrobox ubuntu:24.04 container set up like `cvpro`, so course steps run as written, with `apt`, `git clone` and include paths; Claude keeps the Nix shell for its checks. A route where Claude reached into a container with an unsandboxed `podman exec` was measured and dropped: from a desktop session rootless Podman could not join its user namespace and broke Podman on the host until the probe container was removed (hub records, private).

**Claude Code facts.** `/goal` sets a completion condition; a separate evaluator checks it after each turn, reads only the conversation and runs nothing; a turn limit goes into the condition [doc: code.claude.com/docs/en/goal, 2026-12-12]. `/doctor prompt-audit` exists in Max's version 2.1.332 [measurement: binary search, 2026-12-12]. The built-in Learning output style stays off: modes A and B are richer (`docs/design.md`, "Considered, not taken").

**Earlier attempts.** Two dormant placeholders, `project/modules/cpp/` (one README) and an empty harness folder whose name starts with a Cyrillic letter, merge into `cpp-lab` [measurement: 2026-12-12]. October notes from an earlier simulator project give a C++ skill-gap map (large gaps: C++17, sockets, threads, binary protocols) and practice ideas that fit the board: a binary frame protocol, a ring buffer, latency measurement [Max's notes, 2026-10; re-check before use].

## Sources and trust

| Topic | Wins on conflict |
|---|---|
| C++ language behaviour | the compiler and tests in the module's shell, then cppreference |
| Board facts | the official Arduino manual, then the board itself; shop pages and blogs are leads only |
| Claude Code behaviour | code.claude.com with a check date, then a measurement on Max's PC |
| What Max learns, and how | Max |
| Course content | the course materials, read only |

## Open questions

1. Course format (video with notes, a book, or own program): decides how the module reads lessons. Waits for the materials.
2. A terminal build of MCU sketches on VENTUNO Q (`arduino-app-cli` manages Apps; plain `arduino-cli compile` is shown only for UNO Q) [community, 2026-12-12]: check on the board.

Closed in S3 (2026-12-12):
- Course originals are protected by a request only (`modules/cpp-lab/CLAUDE.md`, Board and course): a deny rule on a folder outside the start folder needs a live test of its anchoring first (hub rule after the 2026-12-06 miss). Sign to add the rule: a course file edited once (`docs/harness.md`, Postponed).
- No GC root for the Nix shell: accepted (H28); a removed tool comes back at the next `nix develop`.
