<!-- Pre-registration. Written on entry to the fundamental check, from what exploration and the experimental mode produced.
     standard: written before the first fundamental run. paper: committed in git before the first fundamental run.
     Never edited after the first fundamental run: changes go to the addendum at the end, dated. -->
# EXP-NNN pre-registration

Written: YYYY-MM-DD, before any fundamental run. Commit (paper): `<hash>`.

## Question and hypothesis

The one question, and the hypothesis the experimental mode left standing (link to the runs that produced it).

## Predictions

| Metric (segment) | Predicted value or direction | Why |
|---|---|---|

## What each result means

| If the result is | Then we conclude | And we do next |
|---|---|---|

## Fixed before running

- Config: `config.yaml` sha256 `<hash>`; the one change against the baseline.
- Data: manifest sha256 `<hash>`; split rule; tuning set (validation) fixed on YYYY-MM-DD.
- Test: used once, by this check only if it is a top-level experiment; children answer on validation. The access goes into the dataset card's test access log.
- Seeds: list; noise threshold rule.
- Analysis: metrics, segments, minimum segment size, how the spread or interval is computed (over seeds, or bootstrap over test samples).
- Baselines: the simplest and the strongest.
- Stop rule and budget.

## Addendum

- YYYY-MM-DD <what changed after the first fundamental run, why, which conclusions it affects>
