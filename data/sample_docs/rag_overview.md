# Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation, or RAG, is an AI design pattern that combines a search step with a generation step. Instead of relying purely on what a language model memorized during training, RAG retrieves relevant information from an external knowledge source at query time and includes it in the prompt sent to the model.

The pattern has three stages:

1. **Retrieve** — given a user's question, find the most relevant pieces of text from a document collection, typically using embedding-based semantic search.
2. **Augment** — insert the retrieved text into the prompt as additional context for the model.
3. **Generate** — the language model produces an answer that is grounded in the retrieved context, rather than relying solely on its training data.

## Why use RAG?

RAG reduces hallucination because the model is encouraged to answer from the provided context rather than inventing facts. It also allows an assistant to answer questions about private, recent, or highly specific information that the underlying model was never trained on — such as a company's internal documents, a class's course notes, or a product's manual.

## RAG vs. simple context injection

A simpler alternative to RAG is to paste an entire document into the prompt every time. This works for very small documents, but does not scale: most models have a limited context window, and stuffing irrelevant text into the prompt wastes tokens and can reduce answer quality. RAG solves this by selecting only the most relevant chunks of text for each specific question.
