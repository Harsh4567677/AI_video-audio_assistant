import os
import whisper

WHISPER_MODEL = os.getenv("WHISPER_MODEL", "small")

_model = None


def load_model():
    global _model

    if _model is None:
        print("loading model ...")

        _model = whisper.load_model(WHISPER_MODEL)

        print("whisper model loaded successfully")

    return _model

def transcribe_chunk(chunk_path: str, translate: bool = False) -> str:
    model = load_model()

    task = "translate" if translate else "transcribe"

    result = model.transcribe(
        chunk_path,
        task=task
    )

    return result["text"]


def transcribe_all(chunks: list, translate: bool = False):
    full_transcript = ""

    for chunk in chunks:
        text = transcribe_chunk(chunk, translate)
        full_text += text + " "

    return full_text.strip()