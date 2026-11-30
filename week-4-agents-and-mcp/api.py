import logging
import time
from collections import defaultdict, deque
from threading import Lock

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from agri_agent.agent import Agent, BudgetExceeded

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("agri-api")
app = FastAPI(title="Agriculture Knowledge Agent API", version="1.0.0")
agent = None
_hits = defaultdict(deque)
_lock = Lock()
RATE_LIMIT = 10
WINDOW_SECONDS = 60

class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    confirm_actions: bool = False

class AskResponse(BaseModel):
    answer: str
    sources: list[str]
    run_id: str
    steps: int
    tokens: int
    cost_usd: float
    tool_calls: list[dict]

@app.on_event("startup")
def startup():
    global agent
    try:
        agent = Agent()
    except Exception as exc:
        logger.warning("Agent initialization deferred: %s", type(exc).__name__)

@app.get("/health")
def health():
    return {"status":"ok", "agent_ready":agent is not None}

@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest, request: Request):
    global agent
    if agent is None:
        try:
            agent = Agent()
        except Exception:
            raise HTTPException(status_code=503, detail="Agent is not configured. Check API key and vector database.")
    caller = request.client.host if request.client else "unknown"
    now = time.time()
    with _lock:
        bucket = _hits[caller]
        while bucket and now - bucket[0] > WINDOW_SECONDS:
            bucket.popleft()
        if len(bucket) >= RATE_LIMIT:
            raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")
        bucket.append(now)
    started = time.perf_counter()
    try:
        result = agent.ask(payload.question, confirm_actions=payload.confirm_actions)
        latency = (time.perf_counter() - started) * 1000
        # Avoid logging question text, retrieved passages or personal data.
        logger.info(
            "ask ok=true caller=%s q_len=%d latency_ms=%.2f tokens=%d cost_usd=%.8f run_id=%s",
            caller, len(payload.question), latency, result["tokens"], result["cost_usd"], result["run_id"]
        )
        return result
    except BudgetExceeded as exc:
        raise HTTPException(status_code=429, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        logger.exception("ask failed caller=%s q_len=%d", caller, len(payload.question))
        raise HTTPException(status_code=500, detail="The request could not be completed.")
