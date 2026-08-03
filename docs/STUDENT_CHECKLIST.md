# Student Checklist

Use this checklist during Phase 3 (Weeks 5–6) to make sure your project is complete and demo-ready.

## Functional testing

- [ ] Compiled a list of at least 8–10 test questions: some answerable from your documents, some deliberately not.
- [ ] Verified the assistant gives relevant, correct answers for the answerable questions.
- [ ] Verified the assistant says "I don't have enough information..." (or similar) for the unanswerable questions, instead of making something up.
- [ ] Tested an empty query and a very broad/vague query without the app crashing.
- [ ] (Optional) Swapped test questions with another team to simulate real users.

## Performance

- [ ] Measured typical response time per question (target: ~1–3 seconds on a laptop for a small model).
- [ ] If slow: tried reducing `TOP_K`, using a smaller chat model, or reducing `CHUNK_SIZE_WORDS`.
- [ ] Confirmed ingestion doesn't need to re-run on every question (embeddings are cached in SQLite, not recomputed).

## Evaluation & iteration

- [ ] Reviewed a sample of answers for accuracy and conciseness.
- [ ] Checked whether source citations are included when relevant.
- [ ] Adjusted the system prompt, chunk size, or `TOP_K` based on what testing revealed.

## Documentation

- [ ] README explains: what the project does, how to install Foundry Local, how to run ingestion, how to ask questions.
- [ ] Code has comments explaining key sections (ingestion, retrieval, prompt construction).
- [ ] Debug print statements removed or converted to proper logging.
- [ ] (If applicable) Documented any Microsoft Learn modules or tutorials your team followed.

## Presentation prep

- [ ] Problem statement: what user need does your assistant target?
- [ ] Key features: briefly explain your RAG pipeline and data sources.
- [ ] Live demo prepared: at least one question the assistant answers correctly, and one where it correctly says it doesn't know.
- [ ] Lessons learned: one or two insights or challenges the team overcame.
- [ ] (Optional) Custom name or interface polish for your assistant.
