# Assignment 6 — Final Project

## Nine-row minimum bar

| # | Requirement | Evidence / status |
|---|---|---|
| 1 | Clearly defined user and problem | Agriculture knowledge assistant for people seeking source-grounded crop/pest/irrigation guidance; verify target user with your mentor. |
| 2 | Week 1–3 work remains visible | Preserve the existing baseline, deep-learning comparison and RAG evaluation files/PRs. Ensure they are present on the final submission branch or merged base. |
| 3 | Agent has at least three tools, one delivered through MCP | Three tools are implemented in `agri_agent/tools.py` and exposed by `mcp_server.py`; must be tested from a real MCP host. |
| 4 | Logged traces for agent runs | JSONL trace writer in `agri_agent/tracing.py`; run the agent and inspect generated traces. |
| 5 | Ten test cases and honest failure analysis | Ten cases in `agri_agent/evaluation.py`; run them and replace placeholders with actual outcomes and failures. |
| 6 | Deployed demo someone else can open | Not yet deployed. Add a verified public URL after deployment. |
| 7 | README with architecture, results and limitations | Root README includes architecture and sections; fill live URL, actual Week 4 results and failures. |
| 8 | Two-minute demo video | Not recorded. Add a link to the actual video. |
| 9 | Short How I used AI note | Template at `05-readme-and-demo/HOW_I_USED_AI.md`; complete from your own experience. |

## Submission checklist

- [ ] All nine rows are backed by evidence.
- [ ] Week 1–3 files remain visible in the final repository state.
- [ ] Three tools work; at least one is successfully invoked through MCP.
- [ ] Traces can be inspected.
- [ ] Ten cases have real recorded results and failure analysis.
- [ ] Deployed URL is accessible outside your account.
- [ ] README setup works on a clean clone.
- [ ] Demo video is under three minutes and shows the real system.
- [ ] AI-use note is complete and accurate.
- [ ] Pull request description links the live demo, video and reviewed commit.

Do not mark a row complete based on source code existing alone. Run it and keep evidence.
