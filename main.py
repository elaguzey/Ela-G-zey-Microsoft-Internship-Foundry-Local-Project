"""
CLI entry point for the Local RAG Assistant.

Usage:
    python main.py ingest              # build/refresh the SQLite index
    python main.py ask "your question" # ask a single question and exit
    python main.py chat                # interactive Q&A loop
    python main.py hello                # Week-1 "Hello Model" smoke test
"""
import argparse
import sys

from src import pipeline, llm


def cmd_ingest(args):
    print(f"Ingesting documents from '{args.docs_dir or 'data/sample_docs'}' ...")
    count = pipeline.run_ingestion(docs_dir=args.docs_dir)
    print(f"Done. Stored {count} chunks in the database.")


def cmd_ask(args):
    result = pipeline.answer_query(args.question)
    print("\nAnswer:\n" + result["answer"])
    if result["chunks"]:
        print("\nRetrieved sources:")
        for c in result["chunks"]:
            print(f"  - {c.source} (chunk {c.chunk_index}, score={c.score:.3f})")


def cmd_chat(args):
    print("Local RAG Assistant — type 'exit' or 'quit' to stop.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if question.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if not question:
            continue
        result = pipeline.answer_query(question)
        print(f"Assistant: {result['answer']}\n")


def cmd_hello(args):
    print("Running Foundry Local 'Hello Model' test...")
    print(llm.hello_model_test())


def main():
    parser = argparse.ArgumentParser(description="Local RAG Assistant CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_ingest = subparsers.add_parser("ingest", help="Chunk, embed, and store documents")
    p_ingest.add_argument("--docs-dir", default=None, help="Folder of .txt/.md documents")
    p_ingest.set_defaults(func=cmd_ingest)

    p_ask = subparsers.add_parser("ask", help="Ask a single question")
    p_ask.add_argument("question", type=str)
    p_ask.set_defaults(func=cmd_ask)

    p_chat = subparsers.add_parser("chat", help="Interactive Q&A loop")
    p_chat.set_defaults(func=cmd_chat)

    p_hello = subparsers.add_parser("hello", help="Foundry Local smoke test")
    p_hello.set_defaults(func=cmd_hello)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    sys.exit(main())
