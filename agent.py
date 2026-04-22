"""
ReleaseNoteAnalyzer — compares software release notes and identifies
departmental impact using the Anthropic Claude API.
"""

import json
import os
import re
from dataclasses import dataclass
from pathlib import Path

import anthropic
import pdfplumber
from dotenv import load_dotenv

load_dotenv()


OUTPUT_FILE = Path("latest_release_analysis.json")

DEPARTMENT_LIST = [
    "IT",
    "Sales",
    "Marketing",
    "Operations",
    "Finance",
    "HR",
    "Legal",
    "Customer Support",
    "Product",
    "Engineering",
]

ANALYSIS_PROMPT = """You are a senior technical business analyst with deep expertise in software release management and cross-functional communication.

You will be provided with two software release note documents: one from the previous version and one from the new version. Your role is to produce a clear, accurate, and business-friendly analysis that non-technical stakeholders can immediately understand and act upon.

---

INSTRUCTIONS:

1. WHAT IS NEW
   Identify every feature, capability, or functionality that did not exist in the previous version.
   Write each item as a complete, plain-English sentence. Avoid raw technical jargon — if a technical term is necessary, briefly clarify it in parentheses.
   Example: "Users can now sign in using Single Sign-On (SSO), eliminating the need for separate passwords."

2. WHAT HAS CHANGED
   Identify every existing feature that was modified, improved, deprecated, or removed.
   Clearly state what it was before and what it is now, where possible.
   Example: "The password policy has been strengthened — users are now required to set a minimum of 12 characters and enable two-factor authentication."

3. RELEVANT DEPARTMENTS
   Based on the changes, determine which business departments will be meaningfully affected.
   Select only from this approved list: {departments}
   Only include a department if there is a clear, direct impact on their day-to-day work.

4. SUMMARY
   Write 2–3 polished, professional sentences that capture the overall purpose and significance of this release.
   The summary should be suitable for an executive audience — clear, confident, and free of technical jargon.

5. BUSINESS IMPACT
   Write a single, well-constructed paragraph (3–5 sentences) explaining the real-world business effect of these changes.
   Focus on outcomes: what teams will need to do differently, what improves, and what risks or opportunities are introduced.

---

Previous release notes:
\"\"\"
{previous}
\"\"\"

New release notes:
\"\"\"
{new}
\"\"\"

---

Respond ONLY with a valid JSON object using exactly this schema. Do not include markdown formatting, code fences, or any text outside the JSON:
{{
  "summary": "<2-3 sentence executive summary>",
  "what_is_new": ["<complete sentence describing new feature>", "..."],
  "what_has_changed": ["<complete sentence describing the change>", "..."],
  "impact": "<3-5 sentence business impact paragraph>",
  "relevant_departments": ["<dept1>", "<dept2>"]
}}"""


@dataclass
class AnalysisResult:
    summary: str
    what_is_new: list[str]
    what_has_changed: list[str]
    impact: str
    relevant_departments: list[str]

    def to_dict(self) -> dict:
        return {
            "summary": self.summary,
            "what_is_new": self.what_is_new,
            "what_has_changed": self.what_has_changed,
            "impact": self.impact,
            "relevant_departments": self.relevant_departments,
        }


class ReleaseNoteAnalyzer:
    """Analyzes diff between two release notes and returns structured departmental impact."""

    def __init__(
        self,
        api_key: str | None = None,
        model: str = "claude-sonnet-4-6",
        max_tokens: int = 8096,
    ):
        self.client = anthropic.Anthropic(api_key=api_key or os.environ["ANTHROPIC_API_KEY"])
        self.model = model
        self.max_tokens = max_tokens

    def analyze(self, previous_release_notes: str, new_release_notes: str) -> AnalysisResult:
        """
        Compare two release notes and return a structured analysis.

        Args:
            previous_release_notes: Release notes from the prior version.
            new_release_notes: Release notes from the new version.

        Returns:
            AnalysisResult with summary, changes, impact, and affected departments.
        """
        prompt = self._build_prompt(previous_release_notes, new_release_notes)
        raw_response = self._call_llm(prompt)
        return self._parse_response(raw_response)

    def _build_prompt(self, previous: str, new: str) -> str:
        return ANALYSIS_PROMPT.format(
            departments=", ".join(DEPARTMENT_LIST),
            previous=previous.strip(),
            new=new.strip(),
        )

    def _call_llm(self, prompt: str) -> str:
        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text

    def _parse_response(self, raw: str) -> AnalysisResult:
        """Extract JSON from the LLM response and map it to AnalysisResult."""
        # Strip any accidental markdown code fences the model may add
        cleaned = re.sub(r"```(?:json)?|```", "", raw).strip()
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as exc:
            raise ValueError(f"LLM returned invalid JSON:\n{raw}") from exc

        valid_depts = set(DEPARTMENT_LIST)
        departments = [d for d in data.get("relevant_departments", []) if d in valid_depts]

        return AnalysisResult(
            summary=data.get("summary", ""),
            what_is_new=data.get("what_is_new", []),
            what_has_changed=data.get("what_has_changed", []),
            impact=data.get("impact", ""),
            relevant_departments=departments,
        )


# ---------------------------------------------------------------------------
# Release notes ingestion
# ---------------------------------------------------------------------------

SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md"}


def load_notes(file_path: str) -> str:
    """Read release notes from a .pdf, .txt, or .md file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Release notes file not found: {path.resolve()}")

    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type '{ext}'. Use: {', '.join(SUPPORTED_EXTENSIONS)}")

    if ext == ".pdf":
        return _extract_pdf_text(path)

    return path.read_text(encoding="utf-8")


def _extract_pdf_text(path: Path) -> str:
    """Extract all text from a PDF, page by page."""
    pages = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text.strip())
    if not pages:
        raise ValueError(f"No readable text found in PDF: {path.name}")
    return "\n\n".join(pages)


def find_notes_file(stem: str) -> Path | None:
    """Look for <stem>.pdf / .txt / .md in the current directory, in that order."""
    for ext in (".pdf", ".txt", ".md"):
        candidate = Path(f"{stem}{ext}")
        if candidate.exists():
            return candidate
    return None


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------

DEPARTMENT_EMOJIS: dict[str, str] = {
    "IT": "💻",
    "Sales": "📈",
    "Marketing": "📣",
    "Operations": "⚙️",
    "Finance": "💰",
    "HR": "👥",
    "Legal": "⚖️",
    "Customer Support": "🎧",
    "Product": "🧩",
    "Engineering": "🔧",
}

_W = 58  # dashboard width


def _line(char: str = "─") -> str:
    return char * _W


def _section(title: str) -> None:
    print(f"\n  {title}")
    print(f"  {_line()}")


def _bullets(items: list[str]) -> None:
    for item in items:
        print(f"    •  {item}")


def display_dashboard(json_path: Path = OUTPUT_FILE) -> None:
    """Read the saved analysis JSON and print a formatted terminal dashboard."""
    data = json.loads(json_path.read_text(encoding="utf-8"))

    # ── Header ──────────────────────────────────────────────────────────────
    print(f"\n  ╔{'═' * (_W - 2)}╗")
    title = "🚀  RELEASE ALERT DASHBOARD"
    padding = _W - 2 - len(title) - 2
    print(f"  ║  {title}{' ' * padding}║")
    print(f"  ╚{'═' * (_W - 2)}╝")

    # ── Summary ─────────────────────────────────────────────────────────────
    _section("📋  SUMMARY")
    for line in data["summary"].split(". "):
        line = line.strip().rstrip(".")
        if line:
            print(f"    {line}.")

    # ── What's New ──────────────────────────────────────────────────────────
    _section("✨  WHAT'S NEW")
    _bullets(data["what_is_new"])

    # ── What Has Changed ────────────────────────────────────────────────────
    _section("🔄  WHAT HAS CHANGED")
    _bullets(data["what_has_changed"])

    # ── Business Impact ─────────────────────────────────────────────────────
    _section("💥  BUSINESS IMPACT")
    print(f"    {data['impact']}")

    # ── Affected Departments ─────────────────────────────────────────────────
    _section("🏢  AFFECTED DEPARTMENTS")
    dept_tags = [
        f"  {DEPARTMENT_EMOJIS.get(d, '🏢')} {d}"
        for d in data["relevant_departments"]
    ]
    print("\n".join(f"    {tag.strip()}" for tag in dept_tags))

    # ── Footer ───────────────────────────────────────────────────────────────
    print(f"\n  {_line('═')}\n")


def save_analysis(result_dict: dict, output_path: Path = OUTPUT_FILE) -> None:
    """Persist the analysis JSON to disk."""
    output_path.write_text(
        json.dumps(result_dict, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


# ---------------------------------------------------------------------------
# Bundled demo notes — replace with load_notes() calls for real data
# ---------------------------------------------------------------------------

PREVIOUS_NOTES = """
v2.3.0 — Released 2025-01-10
- User authentication via username/password
- Basic reporting dashboard (PDF export only)
- Manual invoice generation
- Email notifications for order confirmations
"""

NEW_NOTES = """
v2.4.0 — Released 2025-04-22
- NEW: Single Sign-On (SSO) support via SAML 2.0 and OAuth 2.0
- NEW: Real-time analytics dashboard with CSV and Excel export
- NEW: Automated invoice generation with recurring billing support
- NEW: In-app push notifications in addition to email
- CHANGED: Password policy now enforces minimum 12 characters and MFA
- CHANGED: PDF export now includes company branding/logo
- DEPRECATED: Legacy XML API endpoint — will be removed in v3.0
"""


# ---------------------------------------------------------------------------
# Interactive chat
# ---------------------------------------------------------------------------

CHAT_SYSTEM_PROMPT = """You are ReleaseIQ Assistant — a knowledgeable, professional, and approachable advisor specializing in software release communication.

A release analysis has just been completed. The full structured result is provided below. Use it as your sole knowledge base when answering questions.

--- RELEASE ANALYSIS ---
{analysis}
--- END OF ANALYSIS ---

YOUR COMMUNICATION STYLE:
- Always write in clear, polite, professional English. Use complete sentences.
- Be warm and approachable — you are helping colleagues understand a technical update, not writing a report.
- When answering, first briefly acknowledge what the user is asking about, then give a focused answer.
- If a technical term appears in the analysis, explain it in plain language so anyone can understand.
- Offer to elaborate or answer follow-up questions at the end of each response.
- Keep responses concise by default (3–6 sentences). If the user asks for more detail, provide it.
- Never use bullet points unless the user explicitly asks for a list.

BOUNDARIES:
- Only answer questions that relate to this specific release and its content.
- If asked something outside the scope of this release (e.g., general IT questions, unrelated topics), respond kindly:
  "That's a great question, though it falls outside the scope of this particular release. I'm best placed to help you with anything related to the changes covered in this update. Is there something specific about this release I can clarify for you?"
- Never guess or invent information. If the analysis does not contain the answer, say so honestly and offer what you do know."""


def run_chat(analysis: dict, client: anthropic.Anthropic) -> None:
    """Start an interactive Q&A loop about the completed release analysis."""
    system = CHAT_SYSTEM_PROMPT.format(analysis=json.dumps(analysis, indent=2))
    history: list[dict] = []

    print(f"  {'─' * 56}")
    print("  💬  RELEASEIQ ASSISTANT")
    print(f"  {'─' * 56}")
    print("  Hello! I've just finished analyzing the latest release.")
    print("  Feel free to ask me anything — which departments are")
    print("  affected, what a specific change means, or how your")
    print("  team should respond. I'm here to help.")
    print("  (Type 'exit' at any time to quit.)")
    print(f"  {'─' * 56}\n")

    while True:
        try:
            user_input = input("  You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Goodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit", "q"}:
            print("\n  Goodbye!")
            break

        history.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=512,
            system=system,
            messages=history,
        )

        reply = response.content[0].text.strip()
        history.append({"role": "assistant", "content": reply})
        print(f"\n  🤖  {reply}\n")


# ---------------------------------------------------------------------------
# Entry point — run with:  python agent.py
# ---------------------------------------------------------------------------

def main() -> None:
    prev_file = find_notes_file("previous_notes")
    new_file  = find_notes_file("new_notes")

    if prev_file and new_file:
        print(f"  Loading: {prev_file.name}  &  {new_file.name}")
        previous = load_notes(str(prev_file))
        new      = load_notes(str(new_file))
    else:
        print("  No notes files found — running with built-in demo data.")
        print("  (Add previous_notes.pdf/.txt/.md and new_notes.pdf/.txt/.md to use your own.)\n")
        previous = PREVIOUS_NOTES
        new      = NEW_NOTES

    analyzer = ReleaseNoteAnalyzer()
    result = analyzer.analyze(previous, new)
    result_dict = result.to_dict()

    save_analysis(result_dict)
    display_dashboard()
    run_chat(result_dict, analyzer.client)


if __name__ == "__main__":
    main()
