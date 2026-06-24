from mem0 import Memory
from openai import OpenAI
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

config = {
    "version": "v1.1",
    "embedder": {
        "provider": "azure",
        "config": {"api-key": OPENAI_API_KEY,  "model": "text-embedding-3-small"},
    },
    "llm": {
        "provider": "azure",
        "config": {"api-key": OPENAI_API_KEY, "model": "gpt-5.4"},
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333
        },
    }
}

memclient = Memory.from_config(config)

