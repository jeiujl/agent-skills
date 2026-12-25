---
name: ads-report-pdf
description: Professional PDF Ad Strategy Report Generator
version: 1.0.0
author: AI Ads Strategist
tags: [ads, pdf, report, strategy, client-ready]
trigger: /ads report-pdf
output: ADS-STRATEGY-REPORT.pdf
---

# PDF Ad Strategy Report Generator

## Skill Purpose
Generate a polished, client-ready PDF advertising strategy report using the ReportLab Python library. This skill scans the current working directory for all ads output files, extracts scores, audience personas, campaign structure, ad copy and budget allocation, compiles them into structured JSON, and produces a professional PDF with a cover page with an Ad Readiness Score gauge, a score dashboard, audience personas, the campaign structure, ad copy samples, the budget with projections, and a 90-day action plan.

## When to Use
- User wants a PDF version of the ad strategy report (not just Markdown)
- User is preparing a deliverable for a client or stakeholder presentation
- User asks for a "polished report", "client-ready report", or "PDF report"
- User wants a visual report with charts, scores, and professional formatting
- Triggered by `/ads report-pdf` or `/ads report-pdf <business name>`

## When to Use PDF vs Markdown

| Format | Best For | Pros | Cons |
|--------|---------|------|------|
| **PDF** | Client presentations, email attachments, proposals, sales collateral | Professional appearance, charts and gauges, printable, consistent formatting | Requires Python script, harder to edit |
| **Markdown** | Internal use, quick reference, iterative editing, version control | Easy to edit, fast to generate, git-friendly | Less visually polished, no charts |

**Rule of thumb:** If the report goes to a client, prospect, or executive, use PDF. If it is for internal use or further editing, use Markdown.

## How to Execute

### Step 1: Check the PDF tool

The script is `scripts/generate_ads_pdf.py` in the ai-ads-strategist folder: `~/.claude/skills/ai-ads-strategist/` in Claude Code, `~/.agents/skills/ai-ads-strategist/` in Codex. It needs one Python package:

```bash
python3 -c "import reportlab" || pip install reportlab
```

(On Windows the command is usually `python`, not `python3`.)

### Step 2: Collect All Available Data

Scan the current working directory for all ads skill outputs. Search for these files:

**Primary data sources (search for all of these):**
- `ADS-STRATEGY-*.md` — Full strategy report (composite scores, all sections)
- `ADS-AUDIENCE*.md` — Audience personas, targeting parameters
- `ADS-COPY-*.md` — Platform-specific ad copy
- `ADS-HOOKS*.md` — Scroll-stopping hooks
- `ADS-CREATIVE-BRIEF*.md` — Creative briefs for all formats
- `ADS-VIDEO-SCRIPTS*.md` — Video ad scripts
- `ADS-FUNNEL*.md` — Campaign funnel architecture
- `ADS-BUDGET*.md` — Budget allocation plan
- `ADS-COMPETITORS*.md` — Competitive intelligence
- `ADS-KEYWORDS*.md` — Keyword strategy (Google Ads)
- `ADS-TESTING-PLAN*.md` — A/B testing plan
- `ADS-LANDING*.md` — Landing page audit
- `ADS-AUDIT*.md` — Performance audit results

**Search command:**
```bash
ls ADS-*.md 2>/dev/null
```

**For each file found**, extract:
- Scores and ratings
- Key findings and recommendations
- Audience personas and segments
- Campaign structure details
- Budget allocations and projections
- Competitive positioning data
- Top ad copy and hooks
- Action items and timelines

### Step 3: Write the JSON data file

Save the extracted data as `ads-report-data.json` in the current directory, with exactly these keys. Leave out a key you have no data for: that section of the PDF then says "Not yet analyzed". Never fill a gap with a guess, an example or a typical number.

A score is a number from 0 to 100 (`72`, `72.5`, `"72/100"` and `"72%"` all work). 0 prints as 0/100, grade F, so leave `score` out when there is no score. The cover shows `url` only when there is no `company_name`.

```json
{
  "company_name": "[Business Name]",
  "url": "[URL]",
  "date": "[Month D, YYYY]",
  "overall_score": 0,
  "executive_summary": "[3 to 5 sentences: the verdict, the critical findings and the quick wins]",
  "categories": {
    "Audience Clarity": {"score": 0, "weight": "25%"},
    "Creative Quality": {"score": 0, "weight": "20%"},
    "Funnel Architecture": {"score": 0, "weight": "20%"},
    "Competitive Position": {"score": 0, "weight": "15%"},
    "Budget Efficiency": {"score": 0, "weight": "20%"}
  },
  "personas": [
    {"name": "[Persona]", "demographics": "[Age, role, income]", "platforms": "[Platforms]", "targeting": "[Targeting settings]"}
  ],
  "targeting_recommendations": ["[Recommendation]"],
  "funnel_stages": [
    {"stage": "TOFU (Awareness)", "objective": "[Goal]", "budget_pct": "[%]", "platforms": "[Platforms]", "ad_types": "[Formats]", "kpis": "[Metrics]"}
  ],
  "ad_samples": [
    {"platform": "[Platform]", "headline": "[Headline]", "primary_text": "[Body copy]", "cta": "[Button]"}
  ],
  "budget_allocation": [
    {"platform": "[Platform]", "allocation": "[%]", "monthly": "[$ per month]"}
  ],
  "projections": {
    "total_budget": "[$ per month]", "impressions": "[Range]", "clicks": "[Range]", "ctr": "[Range]",
    "conversions": "[Range]", "cpa": "[Range]", "roas": "[Range]", "revenue_estimate": "[Range]"
  },
  "action_plan": {
    "Week 1": ["[Action, who does it, where]"],
    "Weeks 2 to 4": ["[Action]"],
    "Months 2 and 3": ["[Action]"]
  }
}
```

Projections must come from the user's own account data or from a source you can name in the summary. If you have neither, leave `projections` out.

### Step 4: Generate the PDF

```bash
python3 ~/.claude/skills/ai-ads-strategist/scripts/generate_ads_pdf.py ads-report-data.json ADS-STRATEGY-REPORT.pdf
```

In Codex use `~/.agents/skills/` instead of `~/.claude/skills/`.

Always pass the data file. `--demo` makes a sample about an invented company with invented numbers, marked as a sample; never send that one to a client.

The script stops and says where the problem is if a score isn't from 0 to 100, a section has the wrong shape, or there is a key it doesn't know (inside a section too), so no data is lost silently. Correct the data file and run it again; don't drop data to get past the message. After writing the PDF it lists the sections and scores marked "Not yet analyzed": tell the user which ones.

Helvetica, the PDF's font, has only Western European letters. The script takes other characters (Cyrillic, Japanese, emoji) from a font on this computer. If no font has them, the PDF shows a box and the script prints a warning that names them. It also warns about Arabic, Hebrew, Indian and Thai writing, which it can't lay out properly. Tell the user about these warnings.

The PDF has seven pages or more:

1. Cover: business name, date, Ad Readiness Score gauge and grade, executive summary.
2. Score dashboard: a bar chart and a table of the category scores.
3. Audience personas and targeting recommendations.
4. Campaign structure by funnel stage.
5. Ad copy samples.
6. Budget by platform and projected monthly metrics, labelled as estimates.
7. 90-day action plan.

Put competitor findings in the executive summary, or deliver them as the Markdown file next to the PDF: the PDF has no page of its own for them.

### Step 5: Post-Generation

After generating the PDF:

1. Verify the file was created:
```bash
ls -la ADS-STRATEGY-REPORT.pdf
```

2. Report the file size and location to the user

3. Suggest next steps:
   - Review the PDF and share with the client or team
   - Run `/ads audit` after 7 days of campaign data
   - Use individual skills to regenerate specific sections

## Handling Missing Data

Not all skills may have been run before generating the PDF. Handle gracefully:

| Data Available | Behavior |
|---------------|----------|
| Full strategy run (all 5 agents) | Generate complete report with all pages |
| Partial data (some agents) | Generate the report; the script marks the missing sections "Not yet analyzed" |
| Only quick snapshot | Generate the report from the snapshot; most sections will say "Not yet analyzed", so suggest the full strategy run first |
| No data files found | Inform user to run `/ads strategy <url>` first |

**Minimum required data:** At least one `ADS-*.md` file must exist. If none are found, display:
```
No ad strategy data found in current directory.
Run '/ads strategy <url>' first to generate the analysis,
then use '/ads report-pdf' to create the PDF report.
```

## Output

The final output is a single PDF file: `ADS-STRATEGY-REPORT.pdf`

Saved to the current working directory alongside the Markdown source files.

## Important Rules
- Always check for existing data files before generating. Never create a PDF with empty, example or guessed data.
- Open the finished PDF and check it before calling it client-ready: the names, the scores and every number must match the source files.
- If the script fails, show the exact error message. If reportlab is missing: `pip install reportlab`.
- Budget projections are estimates, not guarantees. The PDF says so; say so in your message too.
- Include the 90-day action plan whenever the source files have one. It is the section clients act on.
- The PDF filename is always `ADS-STRATEGY-REPORT.pdf`.
