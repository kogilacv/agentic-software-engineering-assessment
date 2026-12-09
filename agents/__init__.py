
import json
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.1:8b"


def requirement_agent(requirement):

    prompt = f"""
You are a senior software engineer.

Analyze the following software requirement:

{requirement}

Return ONLY valid JSON using this structure:

{{
    "problem": "What needs to be built",
    "functional_requirements": [],
    "non_functional_requirements": [],
    "ambiguities": [],
    "assumptions": [],
    "suggested_components": []
}}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()["response"]

    return json.loads(result)
