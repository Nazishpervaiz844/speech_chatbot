import os
import sys
from dotenv import load_dotenv

from audio_utils import record_audio, play_audio
from asr import transcribe
from llm import chat
from tts import synthesize

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
KOKORO_URL = os.getenv("KOKORO_URL", "http://localhost:8880")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5")
RECORD_SECONDS = int(os.getenv("RECORD_SECONDS", 5))
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", 16000))
TTS_VOICE = os.getenv("TTS_VOICE", "af_alloy")

SYSTEM_PROMPT = (
    "You are a helpful voice assistant. "
    "Keep answers short, natural, and conversational. "
    "Do not use bullet points or markdown."
)


def main():
    print("===================================")
    print("      Speech Chatbot is Ready      ")
    print("      Press Ctrl+C to quit         ")
    print("===================================\n")

    history = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        wav_path = None
        try:
            input("Press Enter to record your voice...")

            wav_path = record_audio(
                duration=RECORD_SECONDS,
                sample_rate=SAMPLE_RATE
            )
            print(f"[MIC] Saved temporary recording: {wav_path}")

            user_text = transcribe(wav_path).strip()

            if len(user_text) < 2:
                print("[WARN] No clear speech detected. Try again.\n")
                continue

            reply, history = chat(
                user_text=user_text,
                history=history,
                ollama_url=OLLAMA_URL,
                model=OLLAMA_MODEL
            )

            audio_bytes = synthesize(
                text=reply,
                kokoro_url=KOKORO_URL,
                voice=TTS_VOICE
            )

            with open("last_reply.wav", "wb") as f:
                f.write(audio_bytes)

            print("[TTS] Saved response audio as last_reply.wav")
            play_audio(audio_bytes)
            print()

        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)

        except Exception as e:
            print(f"[ERROR] {e}\n")

        finally:
            if wav_path and os.path.exists(wav_path):
                try:
                    os.remove(wav_path)
                except Exception:
                    pass


if __name__ == "__main__":
    main()