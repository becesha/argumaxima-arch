# Passport: cpp-lab

- **Responsible for:** Max's C++ learning for the edge board (PC, then the board's Linux side, then its microcontroller) and the C++ he writes for it: exercises with tests, then libraries and tools such as an inference runtime or a data protocol.
- **Not responsible for:** the board tests and their `result.json` (`edge`), training models (`cv-lab`), work across modules (the orchestrator), the harness (the hub), the board itself (Max's hands).
- **Owns:** `exercises/`, `debts/`, `plans/`, `reports/`, `docs/`, `course/` (Max's materials, read only for sessions), `flake.nix` and `flake.lock`.
- **Inputs:** course materials in `course/`; plans from the orchestrator in `plans/`; models and protocols from other modules through `../../docs/contracts/`.
- **Outputs:** passing exercises, C++ libraries and executables with their tests, notes in `docs/JOURNAL.md`.
- **State:** [STATE.md](STATE.md), section "Where we are"; escalations under `## Escalations`.
- **Harness:** version from `git describe --tags` in the harness.
- **Works alone:** yes.
