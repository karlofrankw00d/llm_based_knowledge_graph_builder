import openai
import os
openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_knowledge(text):
    prompt = f"Extract entities and relationships from the following text as JSON triples: {text}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
