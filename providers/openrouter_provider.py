## class OpenRouterProvider:
    ## def __init__(self):
       ## print("OpenRouter Provider Loaded")
        
   
   
import requests
import os


class OpenRouterProvider:

    def __init__(self):
        print("OpenRouter Provider Loaded")

    def text_generation(self, prompt, model):

        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}"
            },
            json={
                "model": model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
        )

        return response.json()['choices'][0]['message']['content']