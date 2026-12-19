# JanSahayak (जनसहायक) — AI Government Scheme Assistant

**Live demo:** https://jansahayak-0vpz.onrender.com
> Tell us a few things about yourself → get the Indian government schemes you may qualify for, in **English, हिन्दी and తెలుగు**.

Built for the **SkillUp Hackathon × IBM SkillsBuild** — *AI for Impact → AI for Governance & Citizen Services*.

## The problem
Many citizens never claim benefits they are entitled to because scheme information is scattered, written in complex language and hard to match to their own situation.

## What it does
- **Scheme discovery** — 14 central schemes (farmers, health, housing, women, students, pension, small business, street vendors).
- **Eligibility checker** — a transparent rule engine returns *You likely qualify*, *You may qualify (confirm these details)* or *Not eligible* — and always says **why**.
- **Handles "I don't know"** — skipped questions are treated as unknown, never silently as "no".
- **Multilingual** — full UI, scheme text, reasons and documents in 3 languages.
- **"Explain in simple words"** — powered by **IBM watsonx.ai (Granite)** when configured; works offline with a built-in explainer otherwise.
- **Documents checklist + official link** for every scheme.
- **Privacy** — answers are never stored.

## Architecture
```
Browser (HTML/CSS/JS, no framework)
   │  /api/meta  /api/check  /api/explain
Flask app (app/__init__.py)
   ├── engine.py   rule engine (eq/ne/gte/lte/in + OR-groups, PASS/FAIL/UNKNOWN)
   ├── i18n.py     en/hi/te strings + rule → sentence generator
   ├── llm.py      watsonx.ai explanations  →  template fallback
   └── data/schemes.json   the schemes and their rules (edit this to add more)
```

## Run it
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py                    # open http://127.0.0.1:5000
```
Run tests: `pytest -q`

### Optional: IBM watsonx.ai explanations
```bash
cp .env.example .env     # then fill WATSONX_APIKEY, WATSONX_URL, WATSONX_PROJECT_ID
```
If anything is missing or the call fails, the app automatically falls back to the built-in explainer.

## API
| Method | Path | Body | Returns |
|---|---|---|---|
| GET | `/api/meta?lang=te` | – | form fields + UI text |
| POST | `/api/check` | `{"lang":"en","profile":{"age":65,"is_bpl":true}}` | `eligible`, `maybe`, `not_eligible` lists |
| POST | `/api/explain` | `{"lang":"hi","scheme_id":"pm_kisan","profile":{...}}` | `{"text","source"}` |

## Add a new scheme
Append an object to `app/data/schemes.json` (name/summary/benefit in `en`,`hi`,`te`, `documents`, `apply_url`, `rules`).
Rule examples: `{"field":"age","op":"gte","value":60}` and OR-group `{"any":[rule, rule]}`. `pytest` checks every scheme is fully translated.

## Built with IBM Bob
See [docs/BOB_PROMPTS.md](docs/BOB_PROMPTS.md) for the prompts used to review, extend and document this project in IBM Bob.

## Disclaimer
Guidance only, not legal advice. Scheme rules, amounts and limits change — **verify on the official website or at a Common Service Centre (CSC) before applying.** Eligibility rules here are simplified.

## Roadmap
State schemes (e.g. Andhra Pradesh, Telangana), voice input, WhatsApp bot, more languages, scheme-update scraper.

## License
MIT
