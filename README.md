# Bank Chatbot - RAG con Claude

Chatbot de atención al cliente para un banco construido con RAG (Retrieval Augmented Generation).

## Demo
https://bank-chatbot-fjzybvg2en42s5wvyuyrgk.streamlit.app

## Tech Stack
- LangChain
- Voyage AI Embeddings
- ChromaDB
- Claude (Anthropic)
- Streamlit

## Cómo funciona
1. Los documentos del banco se indexan en ChromaDB usando embeddings de Voyage AI
2. El usuario hace una pregunta
3. Se recuperan los fragmentos más relevantes
4. Claude genera una respuesta basada en esos fragmentos
