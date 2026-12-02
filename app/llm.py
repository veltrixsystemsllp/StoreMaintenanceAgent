import os

from crewai import LLM
from dotenv import load_dotenv

load_dotenv(override=True)

llm = LLM(
    model=os.getenv("MODEL", "groq/qwen/qwen3.8-27b"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2,
)
