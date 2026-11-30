# Assignment 5 â€” README and Demo Video

## Project documentation

The Agriculture Knowledge Agent project documentation has been updated to reflect the implemented system and its verified deployment.

The main project README is available at:

`../README.md`

It documents:

- Project purpose and architecture.
- Technology stack and project structure.
- Installation and environment configuration.
- Agent tools and MCP integration.
- FastAPI endpoints and Streamlit frontend.
- Public Railway deployment URLs.
- Evaluation results and observed failures.
- Safety measures and current limitations.

## Deployment evidence

The application is deployed on Railway.

- **Streamlit frontend:** https://pacific-magic-production-00ebf7f6.up.railway.app
- **FastAPI backend:** https://ai-assignments-nov-2026-production.up.railway.app
- **Health endpoint:** https://ai-assignments-nov-2026-production.up.railway.app/health

Deployment screenshots are stored in `../04-deploy-fastapi/screenshots/`.

## Evaluation and failure analysis

The ten agent evaluation scenarios (A01â€“A10) produced successful outcomes across multiple runs. They were not completed in one uninterrupted full-suite execution.

The evaluation report is available at:

`../evaluation/REPORT.md`

It records the Gemini API rate-limit interruption, subsequent retests, the A10 evaluation-criteria correction, and the limitations of the results.

All five automated unit tests passed.

## AI-use reflection

`HOW_I_USED_AI.md` documents how AI assistance was used during development, an example of an incorrect deployment assumption, an evaluation issue identified during testing, and the checks used before accepting suggestions.

Review this reflection to ensure it accurately represents your own experience.

## Demo Video

The demonstration video has been uploaded.

**[Watch the Agriculture Knowledge Agent demonstration](https://youtu.be/1pAOlLu7yoQ)**

**Current duration:** 3 minutes 35 seconds. This exceeds the requested under-three-minute target, so trimming is still needed if the limit is strictly enforced.

## Remaining Work

- [ ] Trim the demonstration video to under three minutes if the duration limit is strict.
- [ ] Verify the setup from a clean clone in a fresh virtual environment. This verification was skipped due to time constraints.
- [ ] Personally review `HOW_I_USED_AI.md` and confirm that it accurately represents my experience.