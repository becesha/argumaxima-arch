---
name: kb-lookup
description: Find what Max and the ArguMaxima project already know about a topic (CV/ML, datasets, tools, decisions, dead ends) without loading knowledge maps into the main chat. Searches the project's knowledge map and Max's wiki index in a forked context and returns a short answer with paths, sources and status. Use before explaining or deciding something Max may have studied or another module recorded, and when Max asks "что я знаю про X", "мы это решали", "это пробовали". Not for finding or installing tools (Max's own `library` skill).
argument-hint: "<topic or question>"
context: fork
agent: Explore
allowed-tools: Read, Grep, Glob, Bash(grep *), Bash(ls *)
---

# kb-lookup

Question: $ARGUMENTS

You run in a separate context. The caller sees only your final answer, so keep the search noise here and return a compact result.

## Sources, in this order

Paths below are from the harness root; from a module folder `modules/<id>/` prefix them with `../../`.

1. The project map: `project/docs/INDEX.md`. One line per knowledge page, decision and dead end of every module.
2. Your own module's records: `project/modules/<id>/docs/` and `project/modules/<id>/experiments/*/REPORT.md`. Other modules: only their `docs/`, found through the project map; their code and experiments are not searched.
3. Max's wiki: its path is `<WIKI>` in the harness root's `CLAUDE.local.md` (not in git). This forked context does not get that file loaded: read it (`Read` is allowed by the local settings). Its map is `wiki/index.md`, pages under `wiki/`. Read only: never write there.

## How to search

1. Take 3 to 6 keywords from the question, Russian and English, with synonyms (detection, детекция, YOLO, object detection).
2. `grep -n -i` them in the project map and in the wiki's `wiki/index.md`. Never read either map whole.
3. Few hits: `grep -ril` over the module's `docs/` and the wiki's `wiki/`.
4. Open at most 3 pages, the best matches; read only the relevant sections.
5. Nothing relevant: say so. An empty result is an answer; do not stretch weak matches.

## Answer (as long as the findings need)

Usually up to 12 lines. When there is much relevant material, return more, up to about 40 lines, one claim per line and every line with its path; never paste whole pages.

```
Topic: <question in a few words>
- <claim> | <path> | <source label> | <status>
Gaps: <what was not found or is contradictory>
```

Status: project lines carry the status from the index (`draft`, `verified`, `superseded`); wiki pages are always `[wiki, unverified]` unless the page says Max verified it. Wiki tool catalogs are descriptions from posts, never recommendations. If two sources disagree, list both with their dates; do not pick one.
