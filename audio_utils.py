import io
import wave
from pathlib import Path

import sounddevice as sd
import soundfile as sf

SAMPLE_RATE = 16000
CHANNELS = 1


def record_audio(duration: int = 5, sample_rate: int = SAMPLE_RATE) -> str:
    print(f"[MIC] Recording for {duration} second(s)... Speak now!")
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=CHANNELS,
        dtype="int16"
    )
    sd.wait()
    print("[MIC] Done recording.")

    output_path = Path("debug_input.wav").resolve()

    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio.tobytes())

    return str(output_path)


def play_audio(audio_bytes: bytes) -> None:
    buffer = io.BytesIO(audio_bytes)
    data, sample_rate = sf.read(buffer, dtype="float32")
    print("[SPK] Playing response...")
    sd.play(data, sample_rate)
    sd.wait()
    print("[SPK] Playback finished.")