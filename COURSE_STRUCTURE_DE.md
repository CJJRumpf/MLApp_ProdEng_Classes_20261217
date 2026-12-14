# MLApp Production Engineering — Vollständige Kursstruktur

## Der Bogen des Kurses

Dieser Kurs dreht sich um ein einziges Projekt: den **House Hunt Agent** — einen KI-Agenten, der einem Nutzer hilft zu entscheiden, ob ein Haus fair bepreist ist.

Der Kurs ist in zwei klar getrennte Phasen aufgeteilt, und die Reihenfolge ist entscheidend.

**Phase 1 — Bauen.** Du baust den gesamten Agenten von Grund auf: von einer leeren Datei bis zu einer öffentlich erreichbaren URL. Alles lebt in einer einzigen `main.py`. Der Code ist synchron, unoptimiert und absichtlich unaufgeräumt — genau so, wie ein echtes Projekt beginnt. Das Ziel dieser Phase ist, das gesamte System zu verstehen.

**Phase 2 — Härten.** Du nimmst dieselbe funktionierende Codebasis und professionalisierst sie, eine Produktionsanforderung pro Kurs. Tests, Struktur, Resilienz, Sicherheit, Observability, Automatisierung. Das Ziel dieser Phase ist, das System vertrauenswürdig zu machen.

> Man kann Code nicht refaktorieren, der noch nicht existiert. Deshalb bauen wir zuerst und härten danach.

---

## Vollständige Kursstruktur

| # | Phase | Kurs | Was behandelt wird | Was du zum Projekt hinzufügst |
|---|---|---|---|---|
| **1** | 1 | **Einfacher Endpoint + OpenAI API** | FastAPI-Grundlagen; dein erster OpenAI-Aufruf; Request/Response-Modelle mit Pydantic | Ein `/chat`-Endpoint, der eine Nachricht annimmt und eine LLM-Antwort zurückgibt |
| **2** | 1 | **Memory** | Gesprächsverlauf; Session-Handling; wie Zustand in einem zustandslosen HTTP-Server funktioniert | Der Agent erinnert sich innerhalb derselben Session an frühere Turns |
| **3** | 1 | **Tools** | Tool-/Function-Calling; wie das LLM entscheidet, wann es deinen Code aufruft | Ein `predict_price`-Tool, gestützt auf ein vortrainiertes sklearn-Hauspreismodell |
| **4** | 1 | **RAG** | Dokumenten-Ingestion, Chunking, Embeddings, Vektorsuche, Retrieval | Ein `retrieve_docs`-Tool über eine kleine Wissensbasis zum Wohnungsmarkt |
| **5** | 1 | **Agent-Loop** | Der Reason → Act → Observe-Loop; Orchestrierung von Memory, Tools und Retrieval | Der House Hunt Agent erwacht zum Leben — er untersucht ein Haus und gibt ein Urteil ab |
| **6** | 1 | **MCP-Server** | Das Model Context Protocol; Tools als Server bereitstellen; als Client konsumieren | `predict_price` und `retrieve_docs` werden zu einem echten MCP-Server, den der Agent nutzt |
| **7** | 1 | **Docker** | Dockerfiles, Image vs. Container, Multi-Stage-Builds, Umgebungsvariablen | Die App und der MCP-Server werden containerisiert und laufen lokal zusammen |
| **8** | 1 | **Deployment auf Cloud Run** | Images in eine Registry pushen; Deployment in die Cloud; öffentliche URLs; Logs lesen | Der Agent ist live im Internet mit einer öffentlichen URL |
| ═══ | ═══ | ═══ **PHASE-1-CHECKPOINT — Tag `v0.1-working-agent`** ═══ | Ein vollständiger, deployter, funktionierender Agent | ═══ |
| **9** | 2 | **Testen mit PyTest** | pytest, Fixtures, Mocking externer Dienste, FastAPI `TestClient` | Eine Testsuite, die alles abdeckt, was in Phase 1 gebaut wurde |
| **10** | 2 | **Projektstruktur, Packages & FastAPI-Router** | Packages und Imports; Module organisieren; `APIRouter` und `include_router` | `main.py` wird in `routers/`, `services/`, `models/`, `schemas/` aufgeteilt — sicher, weil die Tests dich schützen |
| **11** | 2 | **Async & Nebenläufigkeit** | `async`/`await`, `asyncio.gather`, Background-Tasks | Nicht-blockierende Endpoints, parallele Tool-Aufrufe, Background-Logging |
| **12** | 2 | **Fehlerbehandlung + Retry/Backoff** | Typisierte Exceptions; retrybare vs. fatale Fehler; exponentielles Backoff mit Jitter | Widerstandsfähige Aufrufe an OpenAI, die Vektor-DB und den MCP-Server |
| **13** | 2 | **Circuit Breaker + Graceful Degradation** | Circuit-Breaker-Zustände; Fail-Fast-Verhalten; Fallback-Antworten | Der Agent antwortet weiter mit reduzierter Fähigkeit, wenn eine Abhängigkeit ausfällt |
| **14** | 2 | **Semaphore-Strategien + Timeouts** | Nebenläufigkeitsbegrenzung pro Abhängigkeit; blockierendes vs. Fail-Fast-Acquire; harte Timeouts | Isolierte Kapazität pro Abhängigkeit — ein langsamer Dienst kann den Rest nicht mehr aushungern |
| **15** | 2 | **Caching (exakt → semantisch)** | Exakt-Match-Caching; embedding-basiertes semantisches Caching | Gecachte Vorhersagen, gecachte Retrievals und Wiederverwendung bei nahezu identischen Fragen |
| **16** | 2 | **Admission Control & Sicherheit** | API-Key-Authentifizierung; Rate Limiting; Secrets-Management | Keys erforderlich für API-Aufrufe, Limits pro Key und keine Secrets in Logs, Prompts, Git-Historie oder Images |
| **17** | 2 | **Observability** | Strukturiertes Logging; Correlation IDs; Streaming-Antworten; log-basierte Evaluation | Jede Anfrage ist durchgängig nachvollziehbar; Tokens streamen live zum Client |
| **18** | 2 | **CI/CD & automatisierte Checks** | GitHub Actions; Linting; automatisierte Tests; Evaluations-Gates | Jeder Push wird automatisch gelintet, getestet und evaluiert, bevor er gemerged werden kann |
| **19** | 2 | **Finaler Feinschliff + Demo** | Dokumentation, Architektur-Review, End-to-End-Testing | README, Architekturdiagramm, optionale Streamlit-UI und eine Live-Demo |
| ═══ | ═══ | ═══ **PHASE-2-CHECKPOINT — Tag `v1.0-production-agent`** ═══ | Ein produktionsreifer Agent | ═══ |