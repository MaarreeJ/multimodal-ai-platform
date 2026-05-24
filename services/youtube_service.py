import yt_dlp


class YouTubeService:

    @staticmethod
    def download_video(
        youtube_url,
        output_path="uploads/youtube_video.mp4"
    ):

        ydl_opts = {

            "format": "bestvideo+bestaudio/best",

            "merge_output_format": "mp4",

            "outtmpl": output_path,

            "quiet": False
        }

        with yt_dlp.YoutubeDL(
            ydl_opts
        ) as ydl:

            ydl.download([youtube_url])

        return output_path
    
    
    ### my youtube testing URL-https://www.youtube.com/shorts/MakYXo_W9FM ##