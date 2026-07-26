# DRISHTI: Investigative Intelligence Operating System

**DRISHTI** is an enterprise-grade intelligence platform built to transform state police investigations from a reactive search process into a proactive discovery engine.

Designed for the Karnataka State Police Datathon, DRISHTI shifts the paradigm from "Dashboard CRUD Apps" to an immersive, Palantir-inspired Operating System that continuously uncovers hidden criminal networks, serial patterns, and identity duplicates in real-time.

## 🚀 Core Philosophy
*   **The LLM is not the detective.** The intelligence stems from deterministic algorithms, graph analytics (Neo4j), similarity vectors (pgvector), and spatio-temporal reasoning. 
*   **Aesthetics matter.** The UI leverages a strict Bloomberg/Anduril-inspired enterprise design system. Zero visual clutter. 100% signal.
*   **Explainable AI.** DRISHTI never produces a black-box percentage. Every hypothesis includes a strict *Reasoning Chain* and precise *Evidence Citations*.

## 🧠 The Intelligence Engines
1.  **Identity Resolution Engine**: Unmasks duplicates across districts using Soundex transliteration and fuzzy matching.
2.  **Crime DNA Engine**: Vectorizes Modus Operandi narratives to catch cross-district serial burglars before human officers realize they are connected.
3.  **Contradiction Engine**: Uses spatial-temporal math to catch logical paradoxes (e.g., a suspect cannot commit crimes in Hubballi and Bengaluru within 15 minutes).
4.  **Hypothesis Generator**: Synthesizes the above into actionable alerts, complete with confidence scores and recommended verification steps.

## 🛠 Tech Stack
*   **Frontend**: Next.js 14, TailwindCSS, React Flow (Knowledge Graph), MapLibre GL (Geospatial).
*   **Backend**: FastAPI, Celery (Async Pipelines), Python 3.11.
*   **Databases**: PostgreSQL + pgvector (Relational/Vectors), Neo4j (Graph), Redis (Caching/Queues).
*   **Infrastructure**: Fully Dockerized, Kubernetes-ready manifests, GitHub Actions CI/CD.

## 🏁 Quickstart (Judge Demonstration Mode)
To launch the complete DRISHTI environment, seeded with our adversarial ground-truth dataset:

```bash
make demo
```
*This command resets databases, spins up containers, and generates a cross-district serial burglary pattern guaranteed to highlight DRISHTI's intelligence capabilities.*

**Access Points:**
- **Frontend OS**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000/docs`
- **Graph Browser**: `http://localhost:7474`

## 🏗 System Architecture

### High-Level System Architecture

```mermaid
graph TD
    subgraph Frontend [Next.js Investigation OS]
        UI[Discovery Feed]
        Graph[React Flow Graph]
        Map[MapLibre GL]
        Copilot[Evidence Copilot]
    end

    subgraph Backend [FastAPI Application Layer]
        API[REST API]
        Auth[RBAC Security]
        GraphLayer[Graph Connector]
    end

    subgraph Intelligence [Async Celery Workers]
        IE[Identity Engine]
        CE[Crime DNA Engine]
        TE[Temporal Engine]
        HE[Hypothesis Generator]
    end

    subgraph Data Layer
        PG[(PostgreSQL + pgvector)]
        Neo[(Neo4j Graph)]
        Redis[(Redis Queue/Cache)]
    end

    Frontend -->|REST/HTTP| API
    API <--> Auth
    API <--> GraphLayer
    API -->|Enqueue| Redis
    Redis -->|Consume| Intelligence
    Intelligence --> PG
    Intelligence --> Neo
    GraphLayer --> Neo
    API --> PG
```

### Knowledge Graph Schema

```mermaid
erDiagram
    PERSON {
        string id PK
        string name
        string aadhaar_last4
        boolean is_alias
    }
    FIR {
        string fir_number PK
        string district
        string crime_type
        date timestamp
    }
    VEHICLE {
        string plate_number PK
        string make
    }
    HYPOTHESIS {
        string id PK
        float confidence
        string status
    }

    PERSON ||--o{ FIR : "SUSPECT_IN"
    VEHICLE ||--o{ FIR : "INVOLVED_IN"
    PERSON ||--|{ PERSON : "SIMILAR_TO (Confidence %)"
    FIR ||--|{ FIR : "DNA_MATCH (Confidence %)"
    HYPOTHESIS ||--|{ FIR : "LINKS"
```
