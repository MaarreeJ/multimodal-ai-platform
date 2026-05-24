import base64

from openai import OpenAI

from core.config import OPENAI_API_KEY


class ImageGenerationProvider:

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
        )

    def generate_image(
        self,
        prompt
    ):

        response = self.client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )

        image_base64 = (
            response.data[0].b64_json
        )

        return image_base64
    
    