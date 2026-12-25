# Cost Tracking Reference

> Load this on-demand when the user asks about costs or before batch operations.

## Pricing Table

| Model | Resolution | Cost/Image | Notes |
|-------|-----------|-----------|-------|
| Installed MCP model | Any | Verify before use | Check https://ai.google.dev/gemini-api/docs/pricing and installed MCP config |
| Batch API | Any | Verify before use | Confirm availability and discount before quoting |

Do not quote fixed package prices unless they have been verified at https://ai.google.dev/gemini-api/docs/pricing.

## Free Tier Limits

- ~10 requests per minute (RPM)
- ~500 requests per day (RPD)
- Per Google Cloud project, resets midnight Pacific

## Cost Tracker Commands

On Windows, use `py -3` instead of `python3`.

`log` and `estimate` stop until `~/.banana/pricing.json` exists. Look up the current
prices at https://ai.google.dev/gemini-api/docs/pricing, never guess them, and save
them with the date. Put real prices, in dollars per image, where it says PRICE:

```json
{"checked_date": "YYYY-MM-DD", "models": {"gemini-3.1-flash-image": {"1K": PRICE, "2K": PRICE}}}
```

```bash
# Log a generation
python3 "${CLAUDE_SKILL_DIR}/../seo/extensions/banana/scripts/cost_tracker.py" log --model gemini-3.1-flash-image --resolution 1K --prompt "coffee shop hero"

# View summary (total + last 7 days)
python3 "${CLAUDE_SKILL_DIR}/../seo/extensions/banana/scripts/cost_tracker.py" summary

# Today's usage
python3 "${CLAUDE_SKILL_DIR}/../seo/extensions/banana/scripts/cost_tracker.py" today

# Estimate before batch
python3 "${CLAUDE_SKILL_DIR}/../seo/extensions/banana/scripts/cost_tracker.py" estimate --model gemini-3.1-flash-image --resolution 1K --count 10

# Reset ledger
python3 "${CLAUDE_SKILL_DIR}/../seo/extensions/banana/scripts/cost_tracker.py" reset --confirm
```

## Storage

Ledger stored at `~/.banana/costs.json`. Created automatically on first use.
