import requests


def synthesize(text: str, kokoro_url: str, voice: str = "af_alloy") -> bytes:
    if not text.strip():
        raise ValueError("TTS input text is empty.")

    endpoint = f"{kokoro_url}/v1/audio/speech"

    payload = {
        "model": "kokoro",
        "input": text,
        "voice": voice,
        "response_format": "wav"
    }

    response = requests.post(endpoint, json=payload, timeout=120)
    response.raise_for_status()

    print("[TTS] Audio received.")
    return response.content