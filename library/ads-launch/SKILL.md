---
name: ads-launch
description: "Draft or explicitly apply a paid-ad campaign launch through Claude Ads capability-gated adapters. Use for campaign creation, launch plans, publishing ads, activating campaigns, uploading creative, or requests to push a campaign live."
---

# Campaign Launch

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

Default to `--draft`.

1. Load the validated setup profile, account snapshot, campaign plan, creative
   manifest, platform capability manifest, policy findings, and tracking checks.
2. Refuse a draft that lacks account/object scope, objective, conversion, budget,
   dates, targeting, assets, destinations, measurement, or policy eligibility.
3. Produce a deterministic mutation plan with exact proposed objects, before/after
   state, blast radius, learning impact, owner, success measure, verification
   window, idempotency key, audit destination, and rollback.
4. For `--apply`, require the exact operation to be enabled and independently
   tested, then obtain explicit approval for that exact plan.
5. Apply the smallest reversible change, verify remote state, and preserve the
   immutable audit and rollback record.

Missing ceilings, stale account state, changed remote state, incomplete tracking,
failed policy review, or an unavailable adapter blocks apply. Permanent deletion is
not supported.

