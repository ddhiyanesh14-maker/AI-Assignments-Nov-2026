# Agriculture Knowledge Agent — Week 4 Final Project

A tool-using agriculture knowledge assistant built on the Week 3 RAG corpus. It retrieves passages from the user's agricultural PDFs, calculates transparent field-water volumes, and can save a user-confirmed note. The same capabilities are exposed through a Gemini function-calling agent, an MCP server, a FastAPI service and a Streamlit demo.

> **Status:** Source implementation scaffold is prepared. Live API tests, real ten-case evaluation, MCP host screenshot, public deployment, clean-clone verification and demo video must be completed with your own API key, Week 3 PDF corpus and hosting account. No test results or live URL are fabricated here.

## Architecture

```mermaid
flowchart TD
    U[User / Streamlit UI] --> API[FastAPI /ask]
    API --> AG[Gemini Agent Loop]
    AG -->|tool call| RAG[Chroma + MiniLM document lookup]
    AG -->|tool call| CALC[Water-volume calculator]
    AG -->|confirmed tool call| SAVE[Safe note writer]
    RAG --> DOCS[Week 3 agriculture PDF chunks]
    AG --> TR[JSONL traces]
    MCP[MCP Host] --> MC[MCP Client]
    MC --> MS[MCP Server]
    MS --> RAG
    MS --> CALC
    MS --> SAVE
    AG --> ANS[Answer + citations]
    ANS --> API
    API --> U
```

## Project structure

- `agri_agent/agent.py` — capped Gemini think/act/observe loop.
- `agri_agent/tools.py` — document lookup, water calculator and guarded note writer.
- `agri_agent/rag.py` — adapter for the Week 3 Chroma collection.
- `agri_agent/tracing.py` — JSONL trace writer.
- `agri_agent/evaluation.py` — ten-case evaluation runner.
- `mcp_server.py` — MCP tools and `agriculture://documents` resource.
- `api.py` — FastAPI `/ask` and `/health` endpoints with request validation and per-IP rate limit.
- `streamlit_app.py` — small UI that displays answers and citations.
- `ingest_pdfs.py` — optional way to rebuild Chroma from the Week 3 PDFs.

## Setup

Tested setup target: Python 3.11.

1. Clone the repository and enter this directory.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env`, then set `GEMINI_API_KEY` in your environment. Never commit `.env`.
5. Put the Week 3 agriculture PDFs in `data/documents/` (the directory is ignored by Git). If your Week 3 `chroma_db/` is available, place it at the configured path. Otherwise rebuild it:
   ```bash
   python ingest_pdfs.py --input-dir data/documents --db-dir chroma_db
   ```
   For scanned PDFs, run the OCR workflow from Week 3 before indexing.
6. Run the local tests:
   ```bash
   pytest -q
   ```
7. Run the API and UI in separate terminals:
   ```bash
   uvicorn api:app --reload
   streamlit run streamlit_app.py
   ```

## Environment variables

| Name | Purpose |
|---|---|
| `GEMINI_API_KEY` | Gemini API credential |
| `GEMINI_MODEL` | Model identifier |
| `CHROMA_PATH` | Persistent Chroma directory |
| `CHROMA_COLLECTION` | Chroma collection name |
| `EMBEDDING_MODEL` | Sentence-transformers model |
| `AGENT_OUTPUT_DIR` | Safe directory for confirmed notes |
| `AGENT_MAX_STEPS` | Maximum model/tool loop steps |
| `AGENT_MAX_TOKENS` | Token budget per request |
| `RATE_LIMIT_PER_MINUTE` | API request limit per caller |
| `INPUT_COST_PER_MILLION` | Current provider input price used for estimate |
| `OUTPUT_COST_PER_MILLION` | Current provider output price used for estimate |
| `API_BASE_URL` | FastAPI base URL used by Streamlit |

## Run the ten-case evaluation

After configuring the API key and Chroma corpus:

```bash
python -m agri_agent.evaluation
```

The runner writes `evaluation/results.json` and JSONL traces to `traces/agent_runs.jsonl`. It reports pass rate, average latency and average estimated cost. Cost is only meaningful if the two pricing environment variables match the current price sheet for the chosen model. The evaluator uses outcome checks that should be reviewed against the actual answers; do not report a pass rate without inspecting failures.

## MCP server

The server exposes three tools:
- `lookup_agriculture_guidance(query, top_k)` — read-only RAG search.
- `calculate_field_water(area_hectares, water_mm)` — arithmetic.
- `save_note_after_confirmation(filename, content, confirmed)` — side effect, confirmation required.

It also exposes the `agriculture://documents` resource. See `03-mcp-server/README.md` for host setup. The host screenshot must be captured from a real connection and committed by the learner.

## API

- `GET /health` — service health.
- `POST /ask` — JSON body `{"question":"...","confirm_actions":false}`.

Example:
```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/ask -H "Content-Type: application/json" -d '{"question":"What do my documents say about maize pests?","confirm_actions":false}'
```

The API caps question length at 500 characters and applies an in-memory per-IP rate limit. For multi-worker production deployment, replace the in-memory limiter with Redis or a platform gateway. Logs omit question text and retrieved passages to reduce personal-data exposure.

## Deployment

Use the Dockerfile with Hugging Face Spaces (Docker SDK) or Railway. Configure secrets in the hosting dashboard, never in Git. Ensure the deployment has access to the Chroma index and model dependencies. Verify the **deployed URL**:
- `/health` returns `status=ok`.
- A real `/ask` query returns an answer and source list.
- Exceeding the configured request limit returns HTTP 429.

**Live demo:** _Add the verified public URL after deployment._

## Results

### Week 3 RAG evaluation

Previously measured in Assignment 05: vector-only answer quality **9.5/15 (63.33%)**; hybrid answer quality **11/15 (73.33%)**. These are the recorded Week 3 results, not Week 4 agent results.

### Week 4 agent evaluation

_Not run in this repository bundle yet. Run the ten-case evaluation and insert the actual pass rate, average latency and average cost from `evaluation/results.json`._

## Failure analysis

Record at least three observed failures after running the system. Use this table rather than inventing failures:

| Failure | Reproduction example | Why it happened | Impact | Mitigation / remaining limitation |
|---|---|---|---|---|
| Retrieval misses relevant passage | _Fill from a real failed query_ | _Inspect retrieved chunks_ | _Describe_ | _Describe_ |
| Model gives incomplete/unsupported answer | _Fill from a real failed query_ | _Inspect context and answer_ | _Describe_ | _Describe_ |
| Agent chooses wrong tool or fails budget | _Fill from a real failed run_ | _Inspect trace_ | _Describe_ | _Describe_ |

## Limitations

- Answers depend on the quality and coverage of the Week 3 PDF corpus.
- OCR and PDF table extraction can lose layout information.
- The simple water calculation is not crop-specific irrigation advice.
- The in-memory API rate limiter is not shared across multiple workers.
- Cost estimates depend on manually configured current model pricing.
- Prompt injection is reduced by treating retrieved text as untrusted, but not eliminated.
- A live deployment, host screenshot and demo video are not included until completed by the account owner.

## How I used AI

Complete `05-readme-and-demo/HOW_I_USED_AI.md` with your own experience. It should identify one suggestion that was wrong, one bug you caught, and what you verify before accepting generated code.

## Demo video

_Add a link to a real two-minute recording after recording the live application._
