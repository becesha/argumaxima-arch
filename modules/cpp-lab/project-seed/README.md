# cpp-lab

C++ for the edge board: Max learns it, then writes real code for it. PC first, then the board's Linux side, then its microcontroller.

| Path | What |
|---|---|
| `flake.nix`, `flake.lock` | the toolchain: `nix develop` here opens a shell with g++, cmake, ninja, clang-tidy, cppcheck, gdb; the lock is created at the first `nix develop` and committed by Max; `flake.nix` must be tracked by git for `nix develop` to see it |
| `course/` | course materials, Max's, read only for sessions |
| `exercises/EX-NNN-<slug>/` | one exercise: `TASK.md`, tests, Max's code, `CMakeLists.txt` |
| `debts/` | Max's understanding debts |
| `plans/`, `reports/` | plans from the orchestrator, reports of module threads |
| `docs/` | journal, skill map, wiki buffer, decisions, dead ends, open questions |

Harness (rules, skills, settings): `modules/cpp-lab/` of the ArguMaxima harness repository.
