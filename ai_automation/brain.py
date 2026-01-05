import requests
import json
import os

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def decide_action(user_input):
    prompt = f"""
You are an automation brain.
Return ONLY valid JSON.
NO explanations. NO extra text.

Available actions:
- send_email
- generate_text
- save_note

Respond in this format ONLY:
{{
  "action": "...",
  "data": {{}}
}}

User request: {user_input}
"""

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload
    )

    response.raise_for_status()
    result = response.json()
    return json.loads(result["choices"][0]["message"]["content"])
