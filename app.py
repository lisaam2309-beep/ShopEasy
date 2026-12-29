import streamlit as st

import llm
import rag

st.set_page_config(page_title="ShopEasy Support", page_icon="🛒")
st.title("🛒 ShopEasy Support")
st.caption("Ask about delivery, returns, payments, orders or warranty.")

if "messages" not in st.session_state:
    st.session_state.messages = []


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("📄 Source: " + ", ".join(message["sources"]))


for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question")

if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    try:
        with st.spinner("Checking our policies..."):
            reply, sources = llm.answer(question, rag.search(question))
    except Exception as error:
        print("Error:", error)
        reply, sources = "Sorry, something went wrong. Please try again shortly.", []

    bot_message = {"role": "assistant", "content": reply, "sources": sources}
    st.session_state.messages.append(bot_message)
    show(bot_message)
