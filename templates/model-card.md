---
# Hugging Face compatible metadata (docs: huggingface.co/docs/hub/model-cards)
license: <spdx id>
library_name: <pytorch | ultralytics | ...>
base_model: <id or none>
datasets: []
model-index:
  - name: <model name>
    results:
      - task: {type: <task>}
        dataset: {name: <name>, type: <id>}
        metrics:
          - {name: <metric>, type: <id>, value: 0.0}
        source: {name: EXP-NNN, url: <link to REPORT.md>}
---

# Model card: <name>

Template after Model Cards for Model Reporting (Mitchell et al., arXiv 1810.03993). Only for a model that leaves the experiment folder.

## Model details

Who, when, version, architecture, training method, license, base weights with source and sha256.

## Intended use

Intended purposes and users; out-of-scope uses.

## Factors

Conditions that change performance (day/night, IR, object size, altitude) and which were evaluated.

## Metrics

Which and why; thresholds; how variation is estimated (seeds, intervals).

## Evaluation data

Dataset card link, split, why chosen.

## Training data

Dataset card link and version (manifest hash).

## Quantitative analyses

Results by factor, each number linked to its EXP report.

## Ethical considerations, caveats

Risks, untested conditions, recommendations.
