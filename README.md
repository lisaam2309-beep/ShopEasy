# ShopEasy Support Bot

A RAG chatbot that answers customer questions only from ShopEasy's policy documents
and shows the source file.

## Run locally
1. pip install -r requirements.txt
2. Put GROQ_API_KEY = "your key" in .streamlit/secrets.toml
3. streamlit run app.py

## Deploy
On Streamlit Community Cloud, set app.py as the main file and add GROQ_API_KEY in Secrets.
