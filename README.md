# 🚀 ReleaseIQ — AI-Powered Release Note Intelligence

> **Turn raw release notes into instant, department-level business intelligence — in seconds.**

---

## The Problem

Every time a software update ships, someone has to manually read through dense technical release notes, figure out what actually changed, and then individually notify every department that might be affected. This process is slow, error-prone, and almost always incomplete. Critical updates get missed. The wrong teams get alerted. Time is wasted.

---

## The Solution

**ReleaseIQ** is an AI agent powered by **Claude (Anthropic)** that automatically:

1. **Ingests** two versions of release notes (previous and new)
2. **Analyzes** the diff to extract exactly what is new, what has changed, and what has been deprecated
3. **Identifies** which business departments are impacted — with zero manual input
4. **Delivers** a clean, structured JSON report and a formatted terminal dashboard, ready to act on

No spreadsheets. No manual triage. No missed updates.

---

## How It Works

```
┌─────────────────────┐     ┌──────────────────────────┐     ┌──────────────────────────┐
│  Previous Release   │     │                          │     │  latest_release_          │
│  Notes (text)       │────▶│   ReleaseNoteAnalyzer    │────▶│  analysis.json           │
│                     │     │   (Claude Sonnet via     │     │                          │
│  New Release        │     │    Anthropic API)        │     │  Terminal Dashboard      │
│  Notes (text)       │────▶│                          │────▶│  (formatted + emojis)    │
└─────────────────────┘     └──────────────────────────┘     └──────────────────────────┘
```

The agent sends a structured prompt to Claude, which acts as a **technical business analyst** — returning a validated JSON object that is then rendered as a professional alert dashboard in the terminal.

---

## Project Structure

```
.
├── agent.py                    # Core agent: analyzer, dashboard renderer, entry point
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
└── latest_release_analysis.json  # Auto-generated output (created on first run)
```

---

## Setup

### 1. Clone & Install

```bash
git clone <your-repo-url>
cd ReleaseIQ

pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the example file and add your Anthropic API key:

```bash
cp .env.example .env
```

Open `.env` and fill in your key:

```env
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

> Get your API key at [console.anthropic.com](https://console.anthropic.com)

### 3. Run

```bash
export $(cat .env | xargs)
python agent.py
```

---

## Sample Output

### Terminal Dashboard

```
  ╔════════════════════════════════════════════════════════╗
  ║  🚀  RELEASE ALERT DASHBOARD                          ║
  ╚════════════════════════════════════════════════════════╝

  📋  SUMMARY
  ──────────────────────────────────────────────────────────
    v2.4.0 introduces SSO, real-time analytics, and automated billing.
    Security has been significantly tightened with mandatory MFA enforcement.

  ✨  WHAT'S NEW
  ──────────────────────────────────────────────────────────
    •  Single Sign-On (SSO) via SAML 2.0 and OAuth 2.0
    •  Real-time analytics dashboard with CSV and Excel export
    •  Automated invoice generation with recurring billing support
    •  In-app push notifications

  🔄  WHAT HAS CHANGED
  ──────────────────────────────────────────────────────────
    •  Password policy now enforces minimum 12 characters and MFA
    •  PDF export now includes company branding/logo
    •  Legacy XML API endpoint deprecated — removal in v3.0

  💥  BUSINESS IMPACT
  ──────────────────────────────────────────────────────────
    IT must configure SSO and enforce the new MFA policy. Finance benefits
    from automated recurring invoicing. Sales and Operations gain real-time
    reporting capabilities.

  🏢  AFFECTED DEPARTMENTS
  ──────────────────────────────────────────────────────────
    💻 IT
    💰 Finance
    📈 Sales
    ⚙️  Operations

  ══════════════════════════════════════════════════════════
```

### JSON Output (`latest_release_analysis.json`)

```json
{
  "summary": "v2.4.0 introduces SSO, real-time analytics, and automated billing...",
  "what_is_new": [
    "Single Sign-On (SSO) via SAML 2.0 and OAuth 2.0",
    "Real-time analytics dashboard with CSV and Excel export"
  ],
  "what_has_changed": [
    "Password policy now enforces minimum 12 characters and MFA",
    "Legacy XML API endpoint deprecated"
  ],
  "impact": "IT must configure SSO; Finance benefits from automated invoicing...",
  "relevant_departments": ["IT", "Finance", "Sales", "Operations"]
}
```

---

## Using Your Own Release Notes

By default, ReleaseIQ runs with bundled demo notes. To use your own, swap the two lines in `main()` inside [agent.py](agent.py):

```python
# Replace these:
previous = PREVIOUS_NOTES
new      = NEW_NOTES

# With these:
previous = load_notes("previous_release.txt")
new      = load_notes("new_release.txt")
```

---

## Tech Stack

| Component | Technology |
|---|---|
| AI Model | Claude Sonnet (`claude-sonnet-4-6`) via Anthropic API |
| Language | Python 3.11+ |
| Output | Structured JSON + formatted terminal UI |
| Dependencies | `anthropic` (sole external dependency) |

---

## Why Claude?

Claude's instruction-following precision is critical here. The agent relies on Claude returning **strictly valid JSON** with no extra formatting — a task where prompt adherence directly determines whether the pipeline works. Claude Sonnet delivers this reliably while remaining fast enough for real-time use in a CI/CD or release workflow context.

---

*Built for the Hackathon — April 2026*
