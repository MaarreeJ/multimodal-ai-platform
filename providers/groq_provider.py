import os
from groq import Groq


class GroqProvider:

    def __init__(self):

        print("Groq Provider Loaded")

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def text_generation(self, prompt, model):

        completion = self.client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return completion.choices[0].message.content