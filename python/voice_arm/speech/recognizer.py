import whisper
import sounddevice as sd
import numpy as np

class SpeechRecognizer:
    def __init__(self, model_name: str = "base", device: int | str | None = None):
        """
        Initialize Whisper model.
        Available sizes: tiny, base, small, medium, large
        """
        self.model = whisper.load_model(model_name)
        self.device = device

    def listen_and_transcribe(self, duration: int = 5, samplerate: int = 16000) -> str:
        """
        Records audio for a fixed duration and transcribes with Whisper.
        """
        print(f"🎙️ Listening for {duration} seconds...")
        audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.float32, device=self.device)
        sd.wait()  # Wait until recording is finished

        # Convert to 16-bit PCM, Whisper expects np.float32 between -1 and 1
        audio = np.squeeze(audio) 

        # Transcribe
        print("📝 Transcribing...")
        result = self.model.transcribe(audio, fp16=False)

        text = result["text"].strip()
        print(f"✅ You said: {text}")
        return text
