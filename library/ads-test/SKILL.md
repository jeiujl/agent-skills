---
name: ads-test
description: "Design and evaluate paid-ad experiments with hypotheses, randomization units, sample-size and duration assumptions, guardrails, platform experiment tools, analysis, and decision rules. Use for A/B test, split test, experiment design, hypothesis, statistical significance, sample size, test duration, or experiment readout."
---

# Paid Media Experiment

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. State the decision, causal hypothesis, treatment, control, randomization unit,
   population, primary metric, guardrails, minimum effect, and stopping rule.
2. Check platform constraints, overlapping experiments, conversion lag, seasonality,
   interference, and measurement quality.
3. Calculate sample and duration from declared assumptions; disclose approximations.
4. Change one decision surface unless the design explicitly estimates interactions.
5. Pre-register exclusions, quality checks, analysis, and decision thresholds.
6. For readout, verify assignment integrity and data completeness before estimating
   effect and uncertainty.
7. Return setup or readout in versioned JSON with a plain-language decision.

Do not repeatedly peek and stop on a favorable result, call underpowered noise a
winner, or generalize beyond the tested population.

