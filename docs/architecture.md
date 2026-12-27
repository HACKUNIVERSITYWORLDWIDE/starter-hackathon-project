# Architecture

```mermaid
flowchart TD
    UI["Frontend: Next.js, TypeScript, Tailwind CSS"]
    API["Backend: FastAPI, Pydantic"]
    DET["Detection: rules and alerts"]
    AI["Gemma: analysis and reasoning (planned)"]
    SF["Snowflake: analytics and history (planned)"]
    REP["Reporting: incident reports (planned)"]
    UI -->|"REST (WebSocket planned)"| API
    API --> DET
    API --> AI
    API --> SF
    API --> REP
```

## Status

| Part | State |
|------|-------|
| Frontend shell and navigation | Working, sections are placeholders |
| `GET /api/v1/health` and OpenAPI docs | Working |
| Incident model, history, finding verification | Working in memory, not exposed by the API |
| Threshold detection engine | Working with one rule, not connected to the API |
| WebSocket, Gemma, Snowflake, scoring, reports | Planned |

## Rules the code follows

1. **Every incident has its own ID and history.** `IncidentService` writes a
   history entry with each change, and status changes need a rationale.
2. **AI output is not a fact.** Findings start unverified. Only an analyst can
   verify one, and its original source stays visible.
3. **Detection is deterministic.** Rules raise alerts and list the events that
   triggered them. AI may explain an alert but does not create it.
4. **Secrets stay out of the repository.** Settings come from `.env`, which Git ignores.
