import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:latest"

def generate_answer(prompt: str, fallback_context: str = "") -> str:
    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        if response.status_code != 200:
            raise Exception(f"HTTP {response.status_code}")

        data = response.json()
        answer = data.get("response", "").strip()

        if answer:
            return answer

        return fallback_response(fallback_context)

    except Exception as e:
        print("[LLM ERROR]", str(e))
        return fallback_response(fallback_context)


def fallback_response(context: str) -> str:
    if context and len(context.strip()) > 0:
        return (
            "Here is relevant career information based on your query:\n\n"
            f"{context}\n\n"
            "Ask for roadmap, skills, salary, or comparison."
        )

    return (
        "I can help with career guidance. "
        "Please ask about a specific role, skills, or roadmap."
    )
