# Module harnesses

One folder per module, `modules/<id>/`, where its sessions start.

```
modules/<id>/
  CLAUDE.md               what is special about this module; the root CLAUDE.md loads too, as a parent
  .claude/settings.json   a full file: settings are not inherited from parent folders
  project-seed/           empty module records, copied to project/modules/<id>/ at the first session
```

What a module gets from the root without copies [doc: code.claude.com/docs/en/memory, skills, settings; 2026-12-06]:
- the root `CLAUDE.md` and `CLAUDE.local.md`, loaded from every parent folder;
- the skills in the root `.claude/skills/`, found in every parent folder up to the repository root;
- the root `.claude/settings.local.json`, read at the repository root even when the session starts in a subfolder.

What a module must carry itself, because project settings and hooks load only from the start folder:
- `permissions.additionalDirectories: ["../../project/modules/<id>"]`, its records (relative path measured, `docs/log.md` M1; the working copy is trusted once);
- the deny and `ask` rules and the sandbox block, copied from `cv-lab` as they are (they name no module);
- the notebook hook, registered as `$CLAUDE_PROJECT_DIR/../../.claude/hooks/notebook-guard.py`, if the module has notebooks (`cpp-lab` has none).

A new module is added through the hub, as a new harness version, on Max's request.

| Module | Since | What |
|---|---|---|
| `cv-lab` | v1.2 | CV/ML experiments in Jupyter, Max's daily module |
| `cpp-lab` | v2.1 | C++ for the edge board: Max learns it, then writes code for it; toolchain from its Nix flake, loaded by a SessionStart hook (v2.1.1); no notebook hook |
