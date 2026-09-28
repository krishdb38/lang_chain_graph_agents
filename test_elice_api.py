#!/usr/bin/env python3
"""Simple script to test Elice OpenAI-compatible API with a chat question."""
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Load .env from project root
load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("OPENAI_API_KEY", "").strip()
if api_key == "ELICE_API_KEY" or not api_key:
    api_key = os.getenv("ELICE_API_KEY", "").strip()
base_url = os.getenv("OPENAI_API_BASE_URL", "").strip() or None

if not api_key or not base_url:
    print("Missing OPENAI_API_KEY (or ELICE_API_KEY) or OPENAI_API_BASE_URL in .env")
    exit(1)

client = OpenAI(api_key=api_key, base_url=base_url)
model = os.getenv("OPENAI_CHAT_MODEL", 'openai/gpt-5-mini' ).strip()

# Simple question
response = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "What is the capital of France? Answer in one short sentence."}],

)

answer = response.choices[0].message.content
print("Question: What is the capital of France?")
print("Answer:", answer)
