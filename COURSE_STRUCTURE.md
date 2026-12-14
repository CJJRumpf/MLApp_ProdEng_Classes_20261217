# MLApp Production Engineering — Complete Course Structure

## The Arc of the Course

This course is built around a single project: the **House Hunt Agent** — an AI agent that helps a user decide whether a house is fairly priced.

It is delivered in two distinct phases, and the order matters.

**Phase 1 — Build it.** You will build the entire agent end-to-end, from an empty file to a deployed public URL. Everything lives in a single `main.py`. It is synchronous, unoptimized, and intentionally messy — exactly how a real project starts. The goal of this phase is to understand the whole system.

**Phase 2 — Harden it.** You will take that same working codebase and professionalize it, one production concern per class. Tests, structure, resilience, security, observability, automation. The goal of this phase is to make the system trustworthy.

> You cannot refactor code that doesn't exist yet. That is why we build first and harden second.

---

## Full Class Structure

| # | Phase | Class | What It Covers | What You Add to the Project |
|---|---|---|---|---|
| **1** | 1 | **Simple endpoint + OpenAI API** | FastAPI fundamentals; your first OpenAI call; request/response models with Pydantic | A `/chat` endpoint that accepts a message and returns an LLM reply |
| **2** | 1 | **Memory** | Conversation history; session handling; how state works in a stateless HTTP server | The agent remembers earlier turns within the same session |
| **3** | 1 | **Tools** | Tool / function calling; how the LLM decides when to call your code | A `predict_price` tool backed by a pre-trained sklearn house-price model |
| **4** | 1 | **RAG** | Document ingestion, chunking, embeddings, vector search, retrieval | A `retrieve_docs` tool over a small housing-market knowledge base |
| **5** | 1 | **Agent loop** | The reason → act → observe loop; orchestrating memory, tools and retrieval | The House Hunt Agent comes to life — it investigates a house and gives a verdict |
| **6** | 1 | **MCP servers** | The Model Context Protocol; exposing tools as a server; consuming them as a client | `predict_price` and `retrieve_docs` become a proper MCP server the agent consumes |
| **7** | 1 | **Docker** | Dockerfiles, image vs. container, multi-stage builds, environment variables | The app and the MCP server are containerized and run together locally |
| **8** | 1 | **Deploy to Cloud Run** | Pushing images to a registry; deploying to the cloud; public URLs; reading logs | The agent is live on the internet with a public URL |
| ═══ | ═══ | ═══ **PHASE 1 CHECKPOINT — tag `v0.1-working-agent`** ═══ | A complete, deployed, working agent | ═══ |
| **9** | 2 | **Testing with PyTest** | pytest, fixtures, mocking external services, FastAPI `TestClient` | A test suite covering everything built in Phase 1 |
| **10** | 2 | **Project structure, packages & FastAPI routers** | Packages and imports; organizing modules; `APIRouter` and `include_router` | `main.py` is split into `routers/`, `services/`, `models/`, `schemas/` — safely, because the tests protect you |
| **11** | 2 | **Async & concurrency** | `async`/`await`, `asyncio.gather`, background tasks | Non-blocking endpoints, parallel tool calls, background logging |
| **12** | 2 | **Error handling + Retry/Backoff** | Typed exceptions; retryable vs. fatal errors; exponential backoff with jitter | Resilient calls to OpenAI, the vector DB and the MCP server |
| **13** | 2 | **Circuit breaker + Graceful degradation** | Circuit breaker states; fail-fast behavior; fallback responses | The agent keeps answering with reduced capability when a dependency is down |
| **14** | 2 | **Semaphore strategies + Timeouts** | Concurrency limiting per dependency; blocking vs. fail-fast acquire; hard timeouts | Isolated capacity per dependency — a slow service can no longer starve the rest |
| **15** | 2 | **Caching (exact → semantic)** | Exact-match caching; embedding-based semantic caching | Cached predictions, cached retrievals, and reuse across near-duplicate questions |
| **16** | 2 | **Admission control & Security** | API-key authentication; rate limiting; secrets management | Keys required to call the API, per-key limits, and no secrets in logs, prompts, git history or images |
| **17** | 2 | **Observability** | Structured logging; correlation IDs; streaming responses; log-based evaluation | Every request is traceable end-to-end; tokens stream live to the client |
| **18** | 2 | **CI/CD & automated checks** | GitHub Actions; linting; automated tests; evaluation gates | Every push is automatically linted, tested and evaluated before it can merge |
| **19** | 2 | **Final polish + demo** | Documentation, architecture review, end-to-end testing | README, architecture diagram, optional Streamlit UI, and a live demo |
| ═══ | ═══ | ═══ **PHASE 2 CHECKPOINT — tag `v1.0-production-agent`** ═══ | A production-grade agent | ═══ |