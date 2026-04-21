import requests


def chat(user_text: str, history: list, ollama_url: str, model: str = "qwen2.5") -> tuple[str, list]:
    history.append({"role": "user", "content": user_text})

    response = requests.post(
        f"{ollama_url}/api/chat",
        json={
            "model": model,
            "messages": history,
            "stream": False
        },
        timeout=300
    )
    response.raise_for_status()

    reply = response.json()["message"]["content"].strip()
    history.append({"role": "assistant", "content": reply})

    print(f"[LLM] Assistant: {reply}")
    return reply, history