## class ClaudeProvider:
    ## def __init__(self):
      ##  print("Claude Provider Loaded")
        
  
  
import anthropic
import os


class ClaudeProvider:

    def __init__(self):

        print("Claude Provider Loaded")

        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def text_generation(self, prompt, model):

        message = self.client.messages.create(
            model=model,
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return message.content[0].text