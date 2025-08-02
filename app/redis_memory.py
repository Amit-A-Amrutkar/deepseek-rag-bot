import os
import redis
import json
from dotenv import load_dotenv

load_dotenv()

class ChatMemory:
    def __init__(self):
        self.client = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379"))
        self.key = "chat_memory"

    def add_memory(self, user_input, ai_output):
        entry = json.dumps({"user": user_input, "ai": ai_output})
        self.client.rpush(self.key, entry)

    def get_memory(self, limit=5):
        items = self.client.lrange(self.key, -limit, -1)
        return [json.loads(i)["user"] + " -> " + json.loads(i)["ai"] for i in items]