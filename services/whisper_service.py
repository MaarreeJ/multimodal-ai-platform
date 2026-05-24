from providers.whisper_provider import (
    WhisperProvider
)


class WhisperService:

    def __init__(self):

        self.provider = WhisperProvider()

    def transcribe(
        self,
        audio_path
    ):

        print("\n=== AUDIO PATH ===")
        print(audio_path)

        transcript = (
            self.provider.transcribe_audio(
                audio_path
            )
        )

        print("\n=== RAW TRANSCRIPT ===")
        print(transcript)

        return transcript