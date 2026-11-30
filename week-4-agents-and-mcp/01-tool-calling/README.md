# Assignment 1 — From Chatbot to Agent: Tool Calling

## Domain and tools

The project remains an agriculture knowledge assistant. It exposes:
1. `search_agriculture_docs(query, top_k)` — retrieves relevant passages from the Week 3 Chroma collection, with source filenames and chunk numbers.
2. `calculate_water_need(area_hectares, water_mm)` — computes water volume using `1 hectare-mm = 10 m³`.

Assignment 2 adds a third, side-effecting tool: a confirmed local note writer.

## Think–act–observe loop

`agri_agent/agent.py` implements a Gemini function-calling loop. Each model response is inspected for function calls. Arguments are dispatched through a strict allow-list, tool results are returned to the model, and the loop stops when a final answer is produced or the step cap is reached.

The maximum number of steps is configured by `AGENT_MAX_STEPS` (default 5). Each model call and tool action is written to JSONL traces.

## Test cases

The ten cases in `agri_agent/evaluation.py` include no-tool/calculation, document lookup, multi-tool sequence and side-effect confirmation scenarios. For the specific three required smoke tests, use:
- No tool: ask a general conversational question unrelated to agriculture.
- One tool: ask for a documented maize pest recommendation.
- Two tools in sequence: ask for document guidance and provide area plus water depth in the same request.

Record the actual run IDs and outcomes after execution; do not mark these complete based on code inspection alone.

## Was an agent necessary?

A fixed water-volume calculation should be a plain function: its inputs and operation are known in advance, so an LLM adds latency, cost and ambiguity. Document lookup followed by a calculation can also be orchestrated by a normal function when the sequence is predetermined. The agent is useful only when user requests vary and the model must decide whether to search, calculate, or combine tools. Even then, the narrow tool allow-list and iteration cap constrain the agent's autonomy.
