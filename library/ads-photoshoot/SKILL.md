---
name: ads-photoshoot
description: "Generate rights-cleared paid-ad product photography variants from an authorized source image and validated brand profile. Triggers on: product photo, product photography, virtual photoshoot, photoshoot, enhance product image, studio shot, lifestyle shot, lifestyle product image, floating product image, ingredient shot."
---

# Product Photography Variants

**Needs:** an image service key or credits, and a product photo the user has rights to.

This skill's folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn't fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the reference files, where it is never filled in. Shared references and tools are in the `claude-ads-ads` skill, installed next to this one; run the Python tools as `PYTHONPATH="${CLAUDE_SKILL_DIR}/../claude-ads-ads/scripts" python3 -m claude_ads_core <command>` (PowerShell: `$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\..\claude-ads-ads\scripts"; py -3 -m claude_ads_core <command>`).

1. Confirm rights to the product image and collect the validated brand profile,
   product facts, intended placements, provider capability, cost ceiling, and output
   root.
2. Preserve product geometry, packaging, logos, labels, color, and material unless
   the operator explicitly approves a change.
3. Define distinct production hypotheses such as studio, contextual use, ingredient
   story, scale/detail, or lifestyle; do not imply unsupported product outcomes.
4. Generate approved aspect ratios and record source hashes, prompt version,
   provider/model, cost, output hashes, and dimensions.
5. Validate product fidelity, visual defects, safe zones, accessibility, and policy.
6. Store assets and manifest atomically inside the run directory.

Human review is mandatory. Do not create deceptive before/after evidence, people or
endorsements without authorization, or regulated claims from visual implication.
