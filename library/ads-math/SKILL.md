---
name: ads-math
description: "Calculate and model paid-media CPA, CPL, CPC, CPM, ROAS, MER, break-even targets, contribution margin, LTV:CAC, impression-share opportunity, budgets, forecasts, and experiment economics. Use for PPC math, ad calculator, break-even analysis, ROAS calculator, CPA calculator, budget forecast, LTV CAC, or MER."
---

# Paid Media Financial Model

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. Identify the decision and collect units, currency, period, tax/refund treatment,
   margin, attribution basis, and uncertainty.
2. Show the formula and map every input to an operator value or cited artifact.
3. Validate denominators, sign, missing values, incompatible windows, and unit
   conversions.
4. Calculate base, downside, and upside cases where uncertainty affects the decision.
5. Keep platform-attributed revenue, blended business revenue, cash flow, and
   contribution margin distinct.
6. Return machine-readable inputs, formulas, outputs, sensitivities, and decision
   implications.

Never fabricate missing financial inputs, hide division-by-zero, or present a point
forecast without its assumptions.

