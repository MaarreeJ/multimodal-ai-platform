## class HFProvider:
    ## def __init__(self):
       ## print("HuggingFace Provider Loaded")
        
from transformers import pipeline


class HFProvider:

    def __init__(self):

        print("HuggingFace Provider Loaded")

        self.pipe = pipeline(
            "text-generation",
            model="gpt2"
        )

    def text_generation(self, prompt, model=None):

        output = self.pipe(prompt)

        return output[0]['generated_text']