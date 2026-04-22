# Release Notes SuccessFactors Agent

Automated agent that detects SAP SuccessFactors release notes, compares them against
the current configuration, generates a PowerPoint and publishes it to ShareNet with
email notifications to key-users. See [CLAUDE.md](CLAUDE.md) for the full specification.

## Setup

1. Create and activate a virtual environment:

   ```
   python -m venv .venv
   .venv\Scripts\activate         # Windows
   source .venv/bin/activate      # macOS / Linux
   ```

2. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in the credentials.

4. Create `data/key_users.json` based on `data/key_users.example.json`.

## Run

```
python main.py
```

## Project structure

Code is organized under `src/` by workflow stage: `release_notes`,
`configuration`, `comparison`, `powerpoint`, `publishing`, and `audit`.
Runtime logs are written to `logs/run-YYYY-MM-DD.jsonl`.
