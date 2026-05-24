import os

from services.ffmpeg_service import (
    FFmpegService
)

from services.whisper_service import (
    WhisperService
)


class VideoService:

    def __init__(self):

        self.whisper_service = (
            WhisperService()
        )

    def process_video(
        self,
        video_path
    ):

        filename = os.path.splitext(
            os.path.basename(video_path)
        )[0]

        audio_output = (
            f"temp/{filename}.mp4"
        )

        print("\n=== EXTRACTING AUDIO ===")
        print(audio_output)

        FFmpegService.extract_audio(
            video_path,
            audio_output
        )

        print("\n=== TRANSCRIBING AUDIO ===")

        transcript = (
            self.whisper_service.transcribe(
                audio_output
            )
        )

        print("\n=== TRANSCRIPT ===")
        print(transcript)

        return transcript