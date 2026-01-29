import os
from typing import Optional, List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

class AIProvider:
    """Base class for AI providers"""
    def get_model_name(self, model_preference: str) -> str:
        raise NotImplementedError("Subclasses must implement get_model_name method")
    
    def is_available(self) -> bool:
        raise NotImplementedError("Subclasses must implement is_available method")

class OpenAIProvider(AIProvider):
    """OpenAI Provider"""
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
    
    def is_available(self) -> bool:
        return bool(self.api_key and self.api_key.startswith("sk-"))
    
    def get_model_name(self, model_preference: str) -> str:
        """
        Map model preferences to OpenAI model names
        
        Args:
            model_preference: One of 'mini', 'standard', 'advanced'
        
        Returns:
            str: OpenAI model name
        """
        # Allow custom models via environment variables
        model_map = {
            "mini": os.getenv("OPENAI_MINI_MODEL", "gpt-4o-mini"),
            "standard": os.getenv("OPENAI_STANDARD_MODEL", "gpt-4o"),
            "advanced": os.getenv("OPENAI_ADVANCED_MODEL", "o1")
        }
        return model_map.get(model_preference, "gpt-4o-mini")

class GeminiProvider(AIProvider):
    """Google Gemini Provider"""
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
    
    def is_available(self) -> bool:
        return bool(self.api_key)
    
    def get_model_name(self, model_preference: str) -> str:
        """
        Map model preferences to Gemini model names
        
        Args:
            model_preference: One of 'mini', 'standard', 'advanced'
        
        Returns:
            str: Gemini model name
        """
        # Allow custom models via environment variables
        model_map = {
            "mini": os.getenv("GEMINI_MINI_MODEL", "gemini-2.0-flash"),
            "standard": os.getenv("GEMINI_STANDARD_MODEL", "gemini-2.0-flash"),
            "advanced": os.getenv("GEMINI_ADVANCED_MODEL", "gemini-1.5-pro")
        }
        return model_map.get(model_preference, "gemini-2.0-flash")

def get_ai_provider() -> tuple[str, AIProvider]:
    """
    Determine which AI provider to use based on available API keys
    
    Priority:
    1. Check AI_PROVIDER env variable (openai or gemini)
    2. If not set, check which API keys are available
    3. Default to OpenAI if both are available
    
    Returns:
        tuple: (provider_name, provider_instance)
    """
    preferred_provider = os.getenv("AI_PROVIDER", "").lower()
    
    openai = OpenAIProvider()
    gemini = GeminiProvider()
    
    # If user specified a preference, use it (if available)
    if preferred_provider == "gemini" and gemini.is_available():
        return ("gemini", gemini)
    elif preferred_provider == "openai" and openai.is_available():
        return ("openai", openai)
    
    # Otherwise, auto-detect
    if openai.is_available():
        return ("openai", openai)
    elif gemini.is_available():
        return ("gemini", gemini)
    else:
        raise ValueError("No AI provider available. Please set OPENAI_API_KEY or GEMINI_API_KEY in your .env file")

def get_model_for_agent(model_preference: str = "mini") -> str:
    """
    Get the appropriate model name for the current AI provider
    
    Args:
        model_preference: One of 'mini', 'standard', 'advanced'
    
    Returns:
        str: Model name with provider prefix for the agents library
        - For Gemini: 'litellm/gemini/model-name'
        - For OpenAI: 'openai/model-name'
    """
    provider_name, provider = get_ai_provider()
    model_name = provider.get_model_name(model_preference)
    
    # Add provider prefix for the agents library
    # Gemini models need to go through LiteLLM
    if provider_name == "gemini":
        full_model_name = f"litellm/gemini/{model_name}"
    else:  # openai
        full_model_name = f"openai/{model_name}"
    
    print(f"Using {provider_name} with model: {model_name}")
    return full_model_name
