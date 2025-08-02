import os
from dotenv import load_dotenv
from langchain.memory.chat_message_histories import RedisChatMessageHistory
from langchain.memory import ConversationBufferMemory
from langchain.chat_models import ChatOpenAI
from langchain.embeddings import OpenAIEmbeddings

load_dotenv()
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

def get_redis_memory(session_id="default_session"):
    message_history = RedisChatMessageHistory(
        session_id=session_id,
        url=REDIS_URL
    )
    return ConversationBufferMemory(
        memory_key="chat_history",
        chat_memory=message_history,
        return_messages=True,
        output_key="answer"
    )

def build_chain():
    from langchain.chains import ConversationalRetrievalChain
    from langchain_community.vectorstores import MongoDBAtlasVectorSearch
    from app.mongo_store import get_collection
    
    collection = get_collection()
    vectorstore = MongoDBAtlasVectorSearch(
        collection=collection,
        embedding=OpenAIEmbeddings()
    )
    
    return ConversationalRetrievalChain.from_llm(
        llm=ChatOpenAI(),
        retriever=vectorstore.as_retriever(),
        memory=get_redis_memory(),
        return_source_documents=True
    )