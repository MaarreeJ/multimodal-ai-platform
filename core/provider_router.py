from providers.openai_provider import OpenAIProvider
from providers.claude_provider import ClaudeProvider
from providers.gemini_provider import GeminiProvider
from providers.groq_provider import GroqProvider
from providers.openrouter_provider import OpenRouterProvider
## from providers.huggingface_provider import HFProvider

def get_provider(provider_name):

    providers = {
        "OpenAI": OpenAIProvider(),
        "Claude": ClaudeProvider(),
        "Gemini": GeminiProvider(),
        "Groq": GroqProvider(),
        "OpenRouter": OpenRouterProvider()
        ## "HuggingFace": HFProvider()
    }

    return providers.get(provider_name)

        