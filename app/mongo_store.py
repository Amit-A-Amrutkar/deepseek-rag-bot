import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client[os.getenv("MONGO_DB", "ragchat")]
collection = db[os.getenv("MONGO_COLLECTION", "docs")]

def store_document(text):
    collection.insert_one({"text": text})

def fetch_all_documents():
    return [doc["text"] for doc in collection.find()]