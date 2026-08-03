# One-Month Project Plan: Local RAG AI Assistant with Microsoft Foundry Local

Reference: [Building Your First Local RAG Application with Foundry Local](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968)

The goal is to guide beginner computer science students through a full-time, one-month summer program in which they build a local Q&A/knowledge assistant using Microsoft Foundry Local for offline model inference and the RAG (Retrieval-Augmented Generation) pattern. By the program's end, each student team will have a working offline Q&A chatbot that can answer questions about a small document collection (course notes, manuals, FAQs) by retrieving information locally and integrating it into an LLM's responses.

## Program Structure

- **Phase 1 – Foundational Learning (Weeks 1–2):** RAG concepts, Foundry Local, embeddings, vector search, SQLite, and prompt-engineering fundamentals.
- **Phase 2 – Project Implementation (Weeks 3–4):** Hands-on development of the RAG application, from data ingestion and retrieval pipeline to app integration with the on-device LLM.
- **Phase 3 – Testing & Documentation (Week 5, optionally Week 6):** System testing/evaluation, performance tuning, documentation, and final presentations.

The schedule is adaptable — topics may overlap between weeks for scaffolding.

---

## Phase 1 (Weeks 1–2): Foundational Learning

**Objectives:** Build a strong conceptual foundation in RAG and local AI tools. By the end of Week 2, students should understand how RAG works and be comfortable with the basic technologies and development environment.

### Week 1: RAG Concept & Local AI Setup

- **Intro to RAG:** the problem it solves, the "retrieve, augment, generate" steps, and the benefits (more accurate answers, reduced hallucinations).
  - *Exercise:* Q&A role-play — one student is the "retriever," another the "LLM," using a one-page document to illustrate how context improves answers.
- **Foundry Local & environment setup:** why it enables fully offline inference, supported platforms, and core features (on-device model downloads, automatic hardware acceleration, Python SDK).
  - *Exercise:* Install the Foundry Local SDK on each machine (Windows and macOS both tested). Run a "Hello Model" smoke test loading a small model and generating a simple completion.
- **Basic Python app structure:** `main.py` with `if __name__ == "__main__":`, organizing code into functions/modules, managing dependencies via `requirements.txt`.
  - *Exercise:* Create a skeleton project folder with a `main.py` that prints a greeting.

**Milestones:** Foundry Local installed and working; a basic project folder with `main.py`; a trivial local inference run successfully.

### Week 2: Core Techniques – Embeddings, Vector Search & SQLite

- **Embeddings & vector similarity:** numeric vector representations of text meaning; similar text → similar vectors; cosine similarity for measuring closeness.
  - *Exercise:* Embed a small list of sentences, embed a query, and compute similarity scores to find the top match (based on a `find_relevant()`-style function).
- **Storing & querying embeddings with SQLite:** why a lightweight local database helps once you scale beyond a few in-memory documents; basic SQL operations (create table, insert, select).
  - *Exercise:* SQL sandbox — create a `documents` table (`id`, `content`, `embedding`), insert sample rows, run queries.
- **Basic prompt engineering for Q&A:** system vs. user prompts, instructing the model to use retrieved text and avoid guessing, "say you don't know" and "include source names" guidelines.
  - *Exercise:* Prompt experiments comparing answers with and without provided context.

**Milestones:** Working knowledge of RAG, Foundry Local, embeddings, and SQLite; a test SQLite database (or schema design); practiced cosine-similarity retrieval in Python; understanding of basic prompt phrasing.

---

## Phase 2 (Weeks 3–4): Project Implementation

**Objectives:** Develop a functional local RAG application by implementing document ingestion, vectorization, retrieval, and LLM integration.

### Week 3: Data Ingestion & Retrieval Pipeline

- **Designing the knowledge base:** choose 5–10 short documents; discuss chunking strategy (~1–3 paragraphs per chunk).
  - *Exercise:* Build an ingestion script that chunks documents, embeds each chunk, and stores chunk + embedding in SQLite. Verify the DB row count matches expectations.
- **Building the retrieval function:** embed the query, compute similarity against all stored vectors (brute-force is fine at this scale), return the top-K chunks.
  - *Exercise:* Implement `get_top_chunks(query)` and test it against sample queries known to be covered by specific documents.

**Milestones:** A populated SQLite database with embeddings, and a working retrieval function.

### Week 4: LLM Integration & Application Assembly

- **Integrating the local chat model:** load a small chat model (e.g., a 3–5B parameter model) via Foundry Local; discuss model-size trade-offs (speed vs. quality).
  - *Exercise:* Implement `answer_query(user_question)` that retrieves context via `get_top_chunks()` and calls the model with a system message instructing it to answer only from context.
- **Building a simple UI** — three options:
  - **Option A (default): CLI** — simplest, keeps focus on backend logic.
  - **Option B: Streamlit/Gradio** — minimal web interface, good for visualization.
  - **Option C: Basic HTML+JS + Flask/Express backend** — for students wanting web-dev experience.
- **Responsible outputs:** always instruct the model to say it doesn't know when context is insufficient; optionally implement source citations.

**Milestones:** A working end-to-end Q&A application using the chosen interface, retrieving from the SQLite knowledge base and generating answers via the local LLM.

---

## Phase 3 (Weeks 5–6): Testing, Evaluation & Documentation

**Objectives:** Refine and test applications, evaluate performance/accuracy, and produce documentation and a final presentation.

### Week 5: System Testing & Evaluation

- **Functional testing:** verify the assistant answers correctly when the answer is present, falls back gracefully when it isn't, and handles edge cases (empty input, overly broad questions). Compile a set of answerable/unanswerable test questions; consider swapping test questions between teams.
- **Performance & debugging:** confirm reasonable response times (~1–3 seconds per question on a typical laptop); discuss optimizations (fewer retrieved chunks, smaller model, caching embeddings).
- **Evaluation & improvement:** self-critique accuracy, conciseness, and citation quality; iterate on prompt format, retrieval count, or chunking.

**Milestone:** Documented test results (queries attempted + correctness) and a list of planned final adjustments.

### Week 6 (or end of Week 5): Documentation & Final Presentation

- **Project documentation:** a README covering purpose, how it works, setup/run instructions, and design decisions/limitations.
- **Code cleanup:** remove debug prints, add comments, ensure consistent style; brief mention of version control best practices.
- **Final presentation prep:** problem statement, key features/components, a live demo (including a case where the assistant correctly says it doesn't know), and lessons learned.

**Milestones:** Completed, documented projects with rehearsed presentations; a demo day where each team presents their working local RAG assistant.

---

## Closing Note

Throughout the program, emphasis is on hands-on learning reinforced by curated resources — official Microsoft documentation and tutorials combined with practical coding exercises — so students build confidence and competence in each component (Foundry Local, RAG, embeddings, vector search, SQLite, and prompt engineering) before integrating them into the final project.
