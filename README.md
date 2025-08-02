# DeepSeek-R1 RAG Chatbot (Minimal - No Embeddings)

This app allows users to:
- Upload PDFs, DOCX, or TXT files
- Store the contents into MongoDB
- Ask questions powered by DeepSeek-R1 via Ollama
- Maintain short memory using Redis

## Setup
1. Start MongoDB and Redis locally
2. Run: `ollama run deepseek-r1`
3. Install requirements: `pip install -r requirements.txt`
4. Launch app: `streamlit run main.py`
