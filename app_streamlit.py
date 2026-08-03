"""
Optional web UI (Option B / stretch goal) for the Local RAG Assistant.

Run with:
    streamlit run app_streamlit.py
"""
import streamlit as st

from src import pipeline, db
import config

st.set_page_config(page_title="Local RAG Assistant", page_icon="🤖")
st.title("🤖 Local RAG Assistant")
st.caption("Runs entirely offline via Microsoft Foundry Local.")

with st.sidebar:
    st.header("Knowledge base")
    try:
        chunk_count = db.count_chunks(config.DB_PATH)
    except Exception:
        chunk_count = 0

    st.write(f"Chunks indexed: **{chunk_count}**")
    if st.button("Re-run ingestion"):
        with st.spinner("Ingesting documents..."):
            count = pipeline.run_ingestion()
        st.success(f"Indexed {count} chunks.")
        st.rerun()

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    with st.chat_message(role):
        st.markdown(text)

question = st.chat_input("Ask a question about your documents...")
if question:
    st.session_state.history.append(("user", question))
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = pipeline.answer_query(question)
        st.markdown(result["answer"])
        if result["chunks"]:
            with st.expander("Sources"):
                for c in result["chunks"]:
                    st.write(f"**{c.source}** (chunk {c.chunk_index}, score={c.score:.3f})")
                    st.caption(c.content)
    st.session_state.history.append(("assistant", result["answer"]))
