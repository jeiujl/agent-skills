---
name: ads-budget
description: "Plan and review paid-media budgets, bidding, pacing, marginal return, targets, constraints, and allocation across supported platforms. Use for ad budget allocation, media budget, bidding strategy, scaling, spend pacing, ROAS target, or investment tradeoffs. Use ads-math for calculations and forecasts."
---

# Budget and Bidding

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. Establish objective, conversion value, gross margin, cash constraints, sales
   capacity, attribution uncertainty, seasonality, and platform minimum evidence.
2. Normalize spend and outcomes to comparable windows and definitions.
3. Calculate break-even boundaries and show formulas, inputs, uncertainty, and
   sensitivity cases.
4. Distinguish committed baseline, controlled experiments, and reserve capacity.
5. Compare hold, reallocate, scale, reduce, or experiment options using marginal
   evidence rather than blended averages alone.
6. Return a decision-complete plan with platform/campaign amount, timing, owner,
   guardrails, success measure, and rollback trigger.

Rules such as 70/20/10, fixed CPA multiples, fixed budget-to-CPA ratios, and fixed
percentage scaling are optional heuristics, never universal authorization.

