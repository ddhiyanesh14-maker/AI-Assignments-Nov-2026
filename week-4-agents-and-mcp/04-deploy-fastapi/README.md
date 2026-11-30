# Assignment 4 — Deploy It as a Service

## Endpoints

- `GET /health` returns service status.
- `POST /ask` accepts a validated `question` (3–500 characters) and optional `confirm_actions` boolean, then returns the answer, sources, run ID, steps, tokens, estimated cost and tool-call summary.

## Safety and operations

- Secrets are read from environment variables.
- `.env.example` contains variable names and blank values only.
- A per-IP in-memory sliding-window limiter returns HTTP 429 after the configured number of requests per minute.
- Each request logs latency, token count, estimated cost and outcome. The question text and document passages are not logged.
- The Streamlit UI displays the answer and source citations.

## Run locally

```bash
uvicorn api:app --reload
streamlit run streamlit_app.py
```

## Deployment status

Deploy the Dockerfile to Hugging Face Spaces (Docker SDK) or Railway. Add `GEMINI_API_KEY` and the other required settings in the platform's secrets/environment panel. Make the Chroma index available to the running service. Do not commit `.env`, PDFs, or the Chroma database.

After deployment, test the public URL:
1. `GET /health` returns HTTP 200 and `status: ok`.
2. `POST /ask` answers a real agriculture question and returns citations.
3. Exceed the per-IP limit and confirm HTTP 429.
4. Record the live URL and test date in the root README.

A live URL is intentionally not supplied until an actual deployment has been created and verified.
