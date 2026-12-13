# Dead ends

Append only. Without a concrete symptom a dead end is useless: the next session will try the same thing.

<!-- entry: ## [YYYY-MM-DD] <what was tried> | symptom: <what exactly happened> | why: <cause if known> | instead: <what to do> -->

## [2026-12-06] Nix devShell with uv-managed Python as the daily environment | symptom: nix-ld is off on Max's PC (`$NIX_LD` empty, no `nix-ld/lib`), so uv's downloaded Python cannot start | why: the route needs a host change Max did not want, and nobody asked first what already ran | instead: Max's existing GPU container (`docs/environment.md`); before designing an environment, ask what already runs

## [2026-12-06] Sandbox `denyWrite: ["**/*.ipynb"]` as the Bash layer of the notebook guard | symptom: the audit of round 1 found it never applies; a smoke-test refusal of a Bash `touch` came from another layer | why: on Linux the sandbox supports only a trailing `/**` in path globs [doc: code.claude.com/docs/en/settings-reference, 2026-12-06] | instead: the deny rule `Edit(//**/*.ipynb)` and the hook for file tools; check platform globs against the settings reference first

## [2026-12-06] Module deny rule `Edit(./**)` to protect the module's harness | symptom: it also blocked every write into the records folder added by `additionalDirectories` (smoke S5) | why: the scope of `./` over added folders was assumed, not documented | instead: rules anchored at the start folder (`Edit(/CLAUDE.md)`, `Edit(/.claude/**)`); test a rule whose scope the docs do not settle before tagging

## [2026-12-06] A copy of the core in every architecture, with copied skills and a diff check | symptom: three copies of skills and deny lists, plus criteria 13 and 14 only to keep them equal (audit of round 1) | why: the core was planned for three platforms; two were dropped | instead: v2, one copy in the root `.claude/` (`docs/design.md`, "One home for shared rules")
