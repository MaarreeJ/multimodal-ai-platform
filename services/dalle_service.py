from providers.image_generation_provider import (
    ImageGenerationProvider
)


class DALLEService:

    def __init__(self):

        self.provider = (
            ImageGenerationProvider()
        )

    def generate_image(
        self,
        prompt
    ):

        image_base64 = (
            self.provider.generate_image(
                prompt
            )
        )

        return image_base64