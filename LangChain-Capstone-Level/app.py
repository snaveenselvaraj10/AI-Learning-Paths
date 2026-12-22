"""Run with: python -m streamlit run app.py"""
import streamlit as st
from rag import BankAssistant, new_memory

st.set_page_config(page_title="AI Banking Assistant", page_icon="🏦")
st.title("🏦 AI Banking Support Assistant")
st.caption("Sarvam AI · LangChain · Sentence Transformers · ChromaDB")
st.info("Educational FAQ assistant. Do not enter account numbers, PINs or OTPs.")

# Keep the assistant and conversation separate for each browser session.
if "assistant" not in st.session_state:
    try:
        with st.spinner("Loading embedding model and knowledge base..."):
            st.session_state.assistant = BankAssistant()
    except Exception:
        st.error("Initialization failed. Check your .env, dependencies and internet connection. See terminal logs.")
        import logging
        logging.exception("Assistant initialization failed")
        st.stop()
    st.session_state.memory = new_memory()
    st.session_state.messages = []

with st.sidebar:
    st.header("Knowledge base")
    st.metric("Indexed FAQs", st.session_state.assistant.collection.count())
    st.write("Memory: last 5 exchanges")
    st.write("Try: What is a fixed deposit? Then: Can I withdraw it early?")
    if st.button("Clear conversation"):
        st.session_state.memory.clear()
        st.session_state.messages.clear()
        st.rerun()


def show_answer(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"])
        if "sources" in message:
            with st.expander("Retrieved FAQ evidence"):
                st.caption("Search query: " + message["query"])
                for faq_id, document in message["sources"]:
                    st.markdown(f"**{faq_id}**")
                    st.text(document)


for message in st.session_state.messages:
    show_answer(message)

if question := st.chat_input("Ask a banking question"):
    user_message = {"role": "user", "text": question}
    st.session_state.messages.append(user_message)
    show_answer(user_message)
    try:
        with st.spinner("Searching FAQs and generating answer..."):
            answer, sources, query = st.session_state.assistant.ask(
                question, st.session_state.memory
            )
        message = {"role": "assistant", "text": answer,
                   "sources": sources, "query": query}
        st.session_state.messages.append(message)
        show_answer(message)
    except Exception:
        import logging
        logging.exception("Question failed")
        st.error("Request failed. Check API access or internet connection and try again.")
