import re

import streamlit as st
from groq import Groq

import config


def answer(question, chunks):
    """Return (reply, list of source files)."""
    if not chunks:
        return config.NOT_FOUND, []

    context = "\n\n".join(
        f"[{n}] ({c['source']})\n{c['text']}" for n, c in enumerate(chunks, 1)
    )
    system = (
        "You are ShopEasy's customer support assistant. Answer ONLY from the context. "
        "Do not use outside knowledge or guess. Be short and friendly. "
        f"If the context does not answer the question, reply exactly: {config.NOT_FOUND}\n"
        "Otherwise, end with a new line listing the context numbers you used, "
        "like this: SOURCES: 1,2"
    )

    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
    response = client.chat.completions.create(
        model=config.GROQ_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
        temperature=0,
        reasoning_effort="low",
        max_completion_tokens=1024,
    )
    text = (response.choices[0].message.content or "").strip()

    if not text or config.NOT_FOUND.lower() in text.lower().replace("\u2019", "'"):
        return config.NOT_FOUND, []

    used = []
    match = re.search(r"SOURCES:\s*([\d,\s\[\]]+)", text)
    if match:
        used = [int(n) for n in re.findall(r"\d+", match.group(1))]
        text = text[:match.start()].strip()

    sources = [chunks[n - 1]["source"] for n in used if 0 < n <= len(chunks)]
    if not sources:
        sources = [chunks[0]["source"]]
    return text, list(dict.fromkeys(sources))
