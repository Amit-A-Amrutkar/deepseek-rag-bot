import streamlit as st
from app.file_loader import load_file_text
from app.mongo_store import store_document, fetch_all_documents
from app.redis_memory import ChatMemory
import os
import subprocess

st.set_page_config(page_title="Deepseek RAG Chat", layout="wide")

st.title("💬 DeepSeek-R1 Chatbot For Technical Design")

chat_history = ChatMemory()

uploaded_file = st.file_uploader("Upload a document (PDF, DOCX, or TXT)", type=["pdf", "docx", "txt"])

if uploaded_file:
    text = load_file_text(uploaded_file)
    store_document(text)
    st.success("✅ Document uploaded and stored!")

prompt = st.chat_input("Ask something...")

if prompt:
    history = chat_history.get_memory()
    full_prompt = f"Context: {' '.join(history)}\nQuestion: {prompt}"

    with st.spinner("💬 Thinking..."):
        try:
            result = subprocess.run(['ollama', 'run', 'deepseek-r1', full_prompt], 
                                  capture_output=True, 
                                  text=True,
                                  encoding='utf-8',
                                  errors='replace')
            if result.returncode != 0:
                st.error(f"Ollama process failed with return code {result.returncode}")
                st.error(f"Error output: {result.stderr}")
                response = "Sorry, I encountered an error processing your request."
            else:
                response = result.stdout
        except subprocess.SubprocessError as e:
            st.error(f"Failed to execute Ollama: {str(e)}")
            response = "Sorry, I encountered an error processing your request."
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")
            response = "Sorry, I encountered an unexpected error."
        finally:    
            st.spinner("💬 Done!")

    chat_history.add_memory(prompt, response)
    st.chat_message("user").write(prompt)
    st.chat_message("ai").write(response)
    st.spinner("💬 Done!")
