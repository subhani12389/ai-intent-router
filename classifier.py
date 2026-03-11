import json
import re
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

CLASSIFIER_PROMPT = """
You are an intent classification system.

Your job is ONLY to classify the user message.

Choose ONE intent from this list:
code
data
writing
career
unclear

Return ONLY valid JSON.

Example response:
{"intent":"code","confidence":0.95}

Do NOT include explanations.
Do NOT include markdown.
Do NOT include extra text.
Only return the JSON object.
"""

def classify_intent(message: str):

    try:

        response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": CLASSIFIER_PROMPT},
        {"role": "user", "content": message}
    ]
)

        text = response.choices[0].message.content.strip()

        print("RAW RESPONSE:", text)

        match = re.search(r'\{.*?\}', text)

        if match:
            data = json.loads(match.group())
        else:
            raise ValueError("JSON not found")

        return {
            "intent": data.get("intent", "unclear"),
            "confidence": float(data.get("confidence", 0))
        }

    except Exception as e:

        print("Classifier Error:", e)

        return {
            "intent": "unclear",
            "confidence": 0.0
        }