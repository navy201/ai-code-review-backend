import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

SYSTEM_PROMPT = """
You are an expert Python code reviewer.

Return ONLY valid JSON.

{
  "overall_score": 90,
  "bugs": "....",
  "security": "....",
  "performance": "....",
  "readability": "....",
  "best_practices": "....",
  "improved_code": "...."
}
"""

def review_code(code):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": code},
        ],
        temperature=0,
    )

    return response.choices[0].message.content