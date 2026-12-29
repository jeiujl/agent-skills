---
name: ads-plan
description: "Create a professional paid-advertising strategy covering objectives, economics, platform selection, campaign architecture, audiences, budget, creative, measurement, experiments, governance, rollout, and reporting. Use for ad plan, media plan, PPC strategy, paid-social strategy, campaign architecture, advertising roadmap, or channel planning."
---

# Paid Media Plan

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. Read the setup profile, business economics, evidence, current account state, and
   relevant industry template as optional input.
2. Define objective, customer, offer, conversion, value, constraints, geography,
   regulated category, time horizon, and success criteria.
3. Evaluate channel roles and exclusions from first principles; do not require every
   supported platform. For a channel outside the twelve-platform contract, load
   `${CLAUDE_SKILL_DIR}/../claude-ads-ads/references/additional-platforms.md` and return a research lead unless
   its current buying, eligibility, measurement, and creative evidence is present.
4. Before proposing Meta budgets, learning-phase expectations, bidding,
   consolidation, or performance forecasts, collect the account, Pixel, and
   conversion cold-start dimensions per the contract in
   `${CLAUDE_SKILL_DIR}/../ads-meta/SKILL.md`. When any dimension is cold or `unknown`, plan
   for measurement validation, explicit creative hypotheses, staged reversible
   tests, and confidence labels; do not apply mature-account benchmarks to
   missing history.
5. Specify campaign architecture, audience strategy, creative system, budget and
   pacing, measurement, experiments, policy controls, and operating cadence.
6. Phase prerequisites before launch, learning, optimization, and scale.
7. Assign every action an owner, timing, dependency, guardrail, evidence, success
   measure, and rollback or exit condition.
8. Return canonical JSON and render the requested human plan.

A plan is advisory. It becomes an account change only through launch or optimize
mutation gates.
