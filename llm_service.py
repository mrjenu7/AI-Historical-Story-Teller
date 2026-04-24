import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_story(event, characters, tone):

    prompt = f"""
You are a historical storyteller.

Create a story in indian english language in 3000 words inspired by real historical events.

Event/Period: {event}
Characters: {characters}
Tone: {tone}

Instructions:
- Base the story on real historical context
- Keep facts realistic (no fantasy elements)
- Add emotional and engaging storytelling
- Clearly mention it's inspired by history, not exact facts

Output:
A well-structured story with beginning, middle, and end.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]