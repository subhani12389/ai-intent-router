import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import PROMPTS

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def route_and_respond(message, intent_obj):

    intent = intent_obj["intent"]

    if intent == "unclear":
        return "Could you clarify your request? Are you asking about coding, data analysis, writing improvement, or career advice?"

    system_prompt = PROMPTS.get(intent)

    response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": message}
    ]
)

    return response.choices[0].message.content