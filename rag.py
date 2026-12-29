import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource
def load_resources():
    model = SentenceTransformer(config.EMBEDDING_MODEL)
    index = faiss.read_index(str(config.INDEX_PATH))
    chunks = json.loads(config.CHUNKS_PATH.read_text(encoding="utf-8"))
    return model, index, chunks


def search(question):
    model, index, chunks = load_resources()
    query = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(query, config.TOP_K)

    results = []
    for score, i in zip(scores[0], ids[0]):
        if i == -1 or score < config.MIN_SCORE:
            continue
        if "staff" in chunks[i]["source"].lower():
            continue
        results.append(chunks[i])
    return results
