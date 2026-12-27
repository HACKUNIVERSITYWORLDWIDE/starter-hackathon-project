# AI analysis (planned)

Gemma will explain incidents and suggest next steps. Nothing here is connected yet.

- `gemma/` model client
- `prompts/` versioned prompts
- `evaluation/` test cases that measure answer quality

Rule: model output is stored as an unverified finding with source `ai`. Only an
analyst can mark it as verified (see `backend/app/models/incident.py`).
