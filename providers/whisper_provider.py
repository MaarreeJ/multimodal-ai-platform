from openai import OpenAI

from core.config import OPENAI_API_KEY


class WhisperProvider:

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
        )

    def transcribe_audio(
        self,
        audio_path
    ):

        with open(audio_path, "rb") as audio_file:

            transcript = (
                self.client.audio.transcriptions.create(
                    model="gpt-4o-mini-transcribe",
                    file=audio_file
                )
            )

        return transcript.text