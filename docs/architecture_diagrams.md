# Architecture Diagrams

## High-Level System Architecture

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

## Knowledge Graph Schema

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
