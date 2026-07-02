import whisper

# Load the model once
model = whisper.load_model("base")

def transcribe_audio(audio_file):
    result = model.transcribe(
        audio_file,
        language="en",
        task="transcribe",
        fp16=False
    )
    return result["text"]