# Technical Whitepaper: The DRISHTI Engine

## 1. Problem Statement
Modern law enforcement is drowning in data. Across Karnataka, thousands of FIRs are filed weekly. A serial burglar targeting Mysuru on Monday and Bengaluru on Wednesday is treated as two isolated incidents by human officers constrained by district silos. Legacy systems rely on *search*—requiring an investigator to know exactly what they are looking for.

## 2. The Innovation: From Search to Discovery
DRISHTI inverts this paradigm. It is a proactive discovery engine. It ingests FIRs via an asynchronous Celery pipeline and passes them through a gauntlet of specialized Intelligence Engines:

*   **Crime DNA Engine**: We do not rely on exact keyword matches. We vectorize Modus Operandi narratives using embedding models and store them in `pgvector`. A cosine similarity search immediately links a "window removal" in Hubballi to a "broken latch" in Bengaluru.
*   **Identity Resolution**: Utilizing phonetic matching (Soundex) combined with partial PII (e.g., Aadhaar last 4 digits), DRISHTI bridges aliases to construct a unified criminal profile in the **Neo4j Knowledge Graph**.

## 3. AI Safety and Explainability
The LLM is explicitly barred from acting as a detective. DRISHTI operates on a philosophy of "Strict Evidence Grounding."
When a Hypothesis is generated, its confidence score is the product of deterministic graph traversal and vector proximity—not an LLM hallucination.
If an officer asks the built-in Copilot a question, the system is architected to return standard responses linked strictly to Evidence Nodes (Citations). If no evidence exists, the Copilot refuses to invent an answer.

## 4. Impact Analysis
Deploying DRISHTI allows the Karnataka State Police to:
1.  **Reduce Time-to-Discovery**: Serial patterns are surfaced within 48 hours, rather than months.
2.  **Break District Silos**: The graph structure inherently ignores jurisdictional boundaries, plotting state-wide criminal networks.
3.  **Optimize Resource Allocation**: High-confidence alerts guide where investigative bandwidth should be focused daily.
