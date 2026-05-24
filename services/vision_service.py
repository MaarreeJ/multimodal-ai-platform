import base64

from providers.vision_provider import (
    VisionProvider
)


class VisionService:

    def __init__(self):

        self.provider = VisionProvider()

    def encode_image(
        self,
        image_path
    ):

        with open(image_path, "rb") as image_file:

            encoded_string = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        return (
            f"data:image/jpeg;base64,"
            f"{encoded_string}"
        )

    def analyze_image(
        self,
        image_path,
        prompt
    ):

        image_base64 = self.encode_image(
            image_path
        )

        response = (
            self.provider.analyze_image(
                image_base64,
                prompt
            )
        )

        return response