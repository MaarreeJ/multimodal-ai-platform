from openai import OpenAI

from core.config import OPENAI_API_KEY


class VisionProvider:

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
        )

    def analyze_image(
        self,
        image_base64,
        prompt="Describe this image in detail."
    ):

        response = self.client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_base64
                            }
                        }
                    ]
                }
            ],

            max_tokens=1000
        )

        return response.choices[0].message.content