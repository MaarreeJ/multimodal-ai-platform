import subprocess


class FFmpegService:

    @staticmethod
    def extract_audio(
        video_path,
        output_audio_path
    ):

        command = [
            "ffmpeg",
            "-y",
            "-i", video_path,
            "-vn",
            "-ac", "1",
            "-ar", "16000",
            "-acodec", "pcm_s16le",
            output_audio_path
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        print("\n=== FFMPEG STDOUT ===")
        print(result.stdout)

        print("\n=== FFMPEG STDERR ===")
        print(result.stderr)

        if result.returncode != 0:

            raise Exception(
                f"FFmpeg failed:\n{result.stderr}"
            )

        return output_audio_path