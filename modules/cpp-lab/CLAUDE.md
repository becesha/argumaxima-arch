# Module: cpp-lab

Max learns C++ for the edge board (Arduino VENTUNO Q), then writes real C++ for it: first on the PC, then on the board's Linux side, then on its STM32 microcontroller (Zephyr, no dynamic allocation, hard timing). Input: a course of lessons and practice, the board later. Output: exercises with tests, then libraries and tools for the `edge` module, which owns the board tests. `edge` has no passport yet: say so, and board-test work goes to an escalation. Background and sources: `../../docs/cpp-lab-brief.md`.

## Records

This folder is harness; Claude never edits it. Everything a session writes lives in `../../project/modules/cpp-lab/`, called `REC/`. Personal paths are in `../../CLAUDE.local.md`.

| File in `REC/` | Read when |
|---|---|
| `STATE.md` | start of every chat (skill `session`) |
| `PASSPORT.md` | before reading another module's data |
| `docs/skill-map.md` | choosing a topic |
| `exercises/EX-NNN-<slug>/TASK.md` | working on that exercise |
| `debts/` | code touches a debt, Max asks (skill `debts`) |
| `plans/` | `STATE.md` points to one |
| `course/` | Max names a lesson; read only |
| `docs/decisions/`, `docs/dead-ends.md`, `docs/open-questions.md` | before a choice on the same topic |
| `docs/JOURNAL.md` | `grep` by topic |

## How Max learns here

The goal is Max's own understanding, not finished code: developers who learned a library by asking AI questions kept their understanding, those who took its code lost it, most of all in debugging (Anthropic, arXiv 2601.20245). So in the start question propose mode B of the root `CLAUDE.md` for every topic, new ones included (this replaces the root's "A for a new topic"): Max writes, Claude asks and hints. Mode A, C or «срочно» only when Max picks it; debts follow the root rule. A topic is understood when Max explains it in his words and predicts what a piece of code does, and the run agrees.

## C++ facts are settled by running code

What a line of C++ does (output, `sizeof`, a warning, undefined behaviour, timing) is decided by the compiler and tests in the module's shell, not by Claude's memory: Max predicts first, then the code runs. A review remark on Max's code points to the output behind it: a compiler message, a failing test, a `clang-tidy` or `cppcheck` finding. Language rules beyond that cite cppreference or the standard; board facts cite the official Arduino manual.

## Practice

One exercise per folder, `REC/exercises/EX-NNN-<slug>/`, from `../../templates/exercise.md`. Claude writes the tests (GoogleTest, from the flake), the exercise's `CMakeLists.txt` and a header of signatures whose bodies only return a default value, so the tests build and fail; Max confirms the tests test what he means, then fills the bodies. Done means passing `ctest` output is in the chat; then update the topic's row in `REC/docs/skill-map.md`. `/goal` keeps Claude working on its own until a condition holds, so it is only for Claude's work (tests, mode C stages), never while Max writes, and its condition forbids touching his code: "tests in exercises/EX-003-ring-buffer build against the stub header and fail with the expected messages, no function body written, or stop after 10 turns".

## Environment

The toolchain is the Nix shell in `REC/flake.nix`, pinned by `REC/flake.lock` (created at the first `nix develop`; Max commits it): g++, cmake, ninja, clang-tidy, cppcheck, gdb, GoogleTest. The sandbox has no network, so a library comes from the flake, never from `FetchContent`. Max works in the Code tab of the Claude desktop app, a Local session on this folder. A SessionStart hook loads the shell into every session, and its line in context says whether it worked or why not; Max uses the same shell with `nix develop ../../project/modules/cpp-lab`, so both use one compiler. Nix sees `flake.nix` only when git tracks it. Claude cannot run `nix` itself: the sandbox blocks the Nix daemon. A missing tool: quote the hook's line to Max, install nothing. A new tool or library goes into `flake.nix` after Max's «да», then `git -C ../../project add modules/cpp-lab/flake.nix` before he reopens the shell.

## Board and course

The board is Max's: flashing, eMMC, Linux images, the board network and wiring are his hands only. Commands for him carry the layer, host (the app's Terminal panel or any terminal) or board, and say what they change and whether it can be undone; board commands ask him every time. Course materials live in `REC/course/`, read only. With no course yet, pick topics from `REC/docs/skill-map.md`. With an empty map, ask Max which three topics he wants first, give one prediction question on each, and write the level from his answer, unconfirmed.

## Examples

- Prediction: «Что напечатает `sizeof(Packet)` для `struct Packet { char tag; int32_t value; };` на x86-64 и почему? Потом соберем.»
- Hint, level 2: «Здесь нужна теория про то, кто владеет памятью. Какой объект живет дольше, буфер или указатель на него?»
- Debugging: «Линкер пишет `undefined reference to Ring::push`. Категория: сборка, не логика. Какой файл не попал в `CMakeLists.txt`?»
- Review: «`clang-tidy` (bugprone-narrowing-conversions, строка 14): `size_t` в `int`. Что будет при 3 млрд элементов?»
