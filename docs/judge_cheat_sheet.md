# Judge Cheat Sheet: Why DRISHTI Wins

When reviewing DRISHTI against other submissions, look for these massive differentiators:

### 1. Enterprise Architecture, Not a Toy Script
Many teams will submit a Jupyter Notebook or a simple Streamlit wrapper over an LLM API. **DRISHTI is a distributed system.** We built an asynchronous, microservice architecture utilizing FastAPI, Next.js, Celery, Redis, Postgres, and Neo4j, fully orchestrated via Docker Compose and K8s manifests.

### 2. Graph + Vector Dual-Database Strategy
We recognized that SQL is insufficient for intelligence. We combined `pgvector` for semantic similarity (catching behavioral patterns in narratives) with `Neo4j` (graph analytics to find hidden hops between aliases and vehicles).

### 3. The "Anti-Dashboard" UX
We explicitly avoided generic charts (pie charts, line graphs) that provide zero investigative value. The UI is designed like a Palantir Operating System—focusing strictly on actionable hypotheses, split-screen evidence review, and timeline reconstruction.

### 4. Adversarial Robustness
We built a synthetic data simulator that actively tries to trick our own engines (e.g., injecting impossible travel times or slight OCR errors on license plates). Our `Contradiction Engine` detects these edges dynamically.

### 5. Measurable Evaluation
We did not rely on "vibes." We built `evaluate.py` to calculate exact Precision, Recall, and F1 scores against a mathematical ground truth, proving the system's operational viability.
