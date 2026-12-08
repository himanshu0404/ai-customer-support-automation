# AI Customer Support Automation

A portfolio-ready starter for an AI customer support, sales and lead-generation assistant.

## Live Demo

Try the application: [AI Customer Support Automation](https://ai-customer-support-automation-xccm.onrender.com/#features)

### Screenshot
<img width="1706" height="969" alt="image" src="https://github.com/user-attachments/assets/06fc87d1-d919-40ae-aa24-72cc3c40a339" />


<!-- Add the provided screenshot to the repository (for example, as `docs/images/ai-customer-support-dashboard.png`) and replace this note with:
![AI Customer Support Automation dashboard](docs/images/ai-customer-support-dashboard.png)
-->

## Features
- FastAPI backend with a chat endpoint
- OpenAI Responses API integration (optional; works in demo mode without a key)
- Lightweight retrieval over a local knowledge base
- Tool-style actions: order lookup, lead capture and human handoff
- React-free responsive chat UI served by FastAPI
- SQLite lead persistence
- Dockerfile and environment template

## Architecture
```mermaid
flowchart TD
  A[Browser chat UI] --> B[FastAPI]
  B --> C[Intent and tool router]
  C --> D[Knowledge retrieval]
  C --> E[Order lookup]
  C --> F[Lead capture - SQLite]
  C --> G[Human handoff]
  B --> H[OpenAI API - optional]
```

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
Open http://localhost:8000. API docs: http://localhost:8000/docs.

Without `OPENAI_API_KEY`, the app runs in deterministic demo mode. Add a key to `.env` to enable model-generated responses. Do not commit `.env`.

## Docker
```bash
docker build -t ai-customer-support .
docker run --env-file .env -p 8000:8000 ai-customer-support
```

## Example prompts
- "What is your return policy?"
- "Where is order ORD-1002?"
- "I want a demo for my company"
- "Please connect me to a human"

## Notes
This is a demonstrator, not a production customer-support system. Before production use, add authentication, rate limiting, tenant isolation, PII retention controls, observability, real CRM/order integrations and security review.
