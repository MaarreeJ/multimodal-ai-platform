## class GeminiProvider:
###   def __init__(self):
##        print("Gemini Provider Loaded")
        
        
        
import google.generativeai as genai
import os


class GeminiProvider:

    def __init__(self):

        print("Gemini Provider Loaded")

        genai.configure(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def text_generation(self, prompt, model):

        model = genai.GenerativeModel(model)

        response = model.generate_content(prompt)

        return response.text