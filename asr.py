import shutil
import subprocess
from pathlib import Path

WHISPER_PROJECT_DIR = Path(
    r"C:\Users\nazis\Desktop\masters_data\speech_processing_assignment_2\openai-whisper-docker"
)

AUDIO_DIR = WHISPER_PROJECT_DIR / "audio-files"


def transcribe(audio_path: str) -> str:
    source = Path(audio_path).resolve()
    target = AUDIO_DIR / source.name

    AUDIO_DIR.mkdir(exist_ok=True)
    shutil.copy2(source, target)

    cmd = [
        "docker",
        "compose",
        "run",
        "--rm",
        "-T",
        "whisper-cpu",
        "whisper",
        source.name,
        "--model",
        "tiny",
        "--language",
        "English",
    ]

    result = subprocess.run(
        cmd,
        cwd=WHISPER_PROJECT_DIR,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    # Extract text from stdout
    lines = result.stdout.strip().split("\n")
    text = lines[-1]

    print(f"[ASR] {text}")
    return text