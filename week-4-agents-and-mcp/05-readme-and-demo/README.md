# Assignment 5 — README and Demo Video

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

The ten agent evaluation scenarios (A01–A10) produced successful outcomes across multiple runs. They were not completed in one uninterrupted full-suite execution.

The evaluation report is available at:

`../evaluation/REPORT.md`

It records the Gemini API rate-limit interruption, subsequent retests, the A10 evaluation-criteria correction, and the limitations of the results.

All five automated unit tests passed.

## AI-use reflection

`HOW_I_USED_AI.md` documents how AI assistance was used during development, an example of an incorrect deployment assumption, an evaluation issue identified during testing, and the checks used before accepting suggestions.

Review this reflection to ensure it accurately represents your own experience.

## Remaining work

- [ ] Record a narrated demonstration video under three minutes.
- [ ] Show the project problem, live application, a successful agent interaction, and one strength and one improvement.
- [ ] Upload the video and add its public link to the main project README.
- [ ] Verify the setup from a clean clone in a fresh virtual environment.

The implementation, deployment, screenshots, and evaluation documentation are available for review. The video and clean-clone verification remain outstanding.