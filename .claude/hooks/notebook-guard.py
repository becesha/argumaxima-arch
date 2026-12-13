#!/usr/bin/env python3
"""PreToolUse hook for Write, Edit, MultiEdit and NotebookEdit (docs/design.md, "Notebooks").

Two guarantees:
1. Claude never writes an .ipynb: notebooks are paired with .py files
   through jupytext, and Claude edits only the .py. This removes the
   JupyterLab autosave collision that overwrote Claude's writes.
2. Max's words are never written, changed or removed by Claude. They live in
   - jupytext percent cells whose header carries the tag "max-conclusion":
       # %% [markdown] tags=["max-conclusion"]
   - any text file, between the markers (spaces and case inside are free)
       <!-- max-conclusion -->  ...  <!-- /max-conclusion -->
   The hook extracts these blocks before and after the write and denies the
   call if the list differs (added, changed or removed). An empty block, as
   templates create it, does not count: Claude may create it, only Max fills it.

Fails closed: if the input cannot be parsed, or the file cannot be read for
a relevant path, the call is denied; any other error exits with code 2,
which blocks the call, and the registration sets "onFailure": "block" for
the case where the hook cannot start at all.
Limits: Bash writes are not seen by this hook. On the Bash side only the
deny rule Edit(//**/*.ipynb) in the module settings and the auto-mode
classifier stand; a sandbox denyWrite glob does not work on Linux (only a
trailing /** is supported). A block opened by a marker
and never closed runs to the end of the file.
"""
import json
import os
import re
import sys

TAG = "max-conclusion"
CELL = re.compile(r"^# %%")
OPEN = re.compile(r"<!--\s*max-conclusion\s*-->", re.I)
CLOSE = re.compile(r"<!--\s*/\s*max-conclusion\s*-->", re.I)


def decide(reason=None):
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason}}))
    sys.exit(0)


def blocks(text):
    """Max's blocks in a text, in order."""
    found = []
    # jupytext percent cells tagged max-conclusion
    cell = None
    for line in text.splitlines():
        if CELL.match(line):
            if cell is not None:
                found.append("\n".join(cell).rstrip())
            cell = [line] if TAG in line.lower() else None
        elif cell is not None:
            cell.append(line)
    if cell is not None:
        found.append("\n".join(cell).rstrip())
    # marker blocks in any text file
    pos = 0
    while True:
        m = OPEN.search(text, pos)
        if not m:
            break
        c = CLOSE.search(text, m.end())
        end = len(text) if not c else c.end()
        found.append(text[m.start():end].rstrip())
        pos = end
    # an empty block (from a template) is not Max's words yet
    return [b for b in found if body(b)]


def body(block):
    """Text of a block without its header, markers and comment signs."""
    if OPEN.match(block):  # a marker block: markers may share a line with the words
        text = CLOSE.sub("", OPEN.sub("", block))
    else:  # a tagged cell: drop the cell header line
        text = CLOSE.sub("", "\n".join(block.splitlines()[1:]))
    return re.sub(r"^\s*#\s?", "", text, flags=re.M).strip()


def main():
    try:
        data = json.load(sys.stdin)
        tool = data.get("tool_name", "")
        args = data.get("tool_input", {}) or {}
        path = args.get("file_path") or args.get("notebook_path") or ""
    except Exception:
        decide("notebook-guard could not parse its input; the write is blocked.")

    if path.lower().endswith(".ipynb") or tool == "NotebookEdit":
        decide("Notebooks are edited only through their paired .py file "
               "(jupytext, skill notebooks). Edit the .py; Max reopens the notebook.")

    if tool in ("Edit", "MultiEdit") and not os.path.exists(path):
        decide(f"notebook-guard: {path} does not exist, so the edit cannot be "
               "checked; the write is blocked. Create the file with Write first.")

    try:
        before = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    except Exception:
        decide(f"notebook-guard could not read {path}; the write is blocked.")

    if tool == "Write":
        after = args["content"]
    elif tool in ("Edit", "MultiEdit"):
        edits = args.get("edits") or [args]
        after = before
        for e in edits:
            old, new = e["old_string"], e["new_string"]
            if e.get("replace_all"):
                after = after.replace(old, new)
            else:
                after = after.replace(old, new, 1)
    else:
        decide()

    if TAG not in before.lower() and TAG not in after.lower():
        decide()
    if blocks(before) != blocks(after):
        decide("This write would add, change or remove Max's words (a "
               "max-conclusion block). Only Max writes them (docs/design.md, section Notebooks). "
               "Leave the block as it is; an empty conclusion stays empty.")
    decide()


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # fail closed: exit 2 blocks the call
        print(f"notebook-guard failed ({type(exc).__name__}); the write is blocked.", file=sys.stderr)
        sys.exit(2)
