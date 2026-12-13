<!-- PASSPORT.md at the module root. Changes rarely; the current state lives in STATE.md, not here. -->
# Passport: <module>

- **Responsible for:** what this module answers or produces.
- **Not responsible for:** what belongs to other modules or the orchestrator.
- **Owns:** data, code and records that live here and nowhere else.
- **Inputs:** files it reads from others (plans in `plans/`, contracts, datasets), with their owners.
- **Outputs:** files others may read (experiment reports, results, dataset cards).
- **State:** [STATE.md](STATE.md), section "Where we are"; escalations under `## Escalations`.
- **Harness:** `git describe --tags` in the harness.
- **Works alone:** yes; what is lost without the orchestrator.
