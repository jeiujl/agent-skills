---
name: ads-creative
description: "Audit paid-ad copy, images, video, hooks, concepts, format coverage, platform-native fit, message match, creative fatigue, accessibility, and policy across supported platforms. Use for creative audit, ad creative, creative fatigue, creative diversity, ad copy review, video review, image review, or production priorities."
---

# Creative Audit

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. Inventory assets by concept, hook, offer, format, placement, audience, date, and
   performance window; cosmetic resizes are not distinct concepts.
2. Load only active-platform specifications and current policy sources.
3. Evaluate attention, clarity, brand/offer evidence, platform-native execution,
   accessibility, destination match, format/safe-zone compliance, and disclosure.
4. Diagnose fatigue only from time-series delivery and response evidence, not age
   alone.
5. Keep creative quality, format compliance, and measured performance separate.
6. Return prioritized refresh or experiment briefs with hypothesis, audience,
   format, owner, success measure, and evidence.

Do not claim a universal refresh cadence, creative count, sound behavior, or
performance threshold. Preserve human review for emotional and cultural judgment.

