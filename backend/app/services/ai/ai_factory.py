from typing import Optional
from .base_ai_provider import BaseAIProvider
from .mock_ai_provider import MockAIProvider
from app.config import settings


class AIProviderFactory:
    """Factory to create AI provider instances"""

    @staticmethod
    def create_provider(provider_type: Optional[str] = None) -> BaseAIProvider:
        """Create AI provider based on configuration"""
        if provider_type is None:
            provider_type = settings.AI_PROVIDER

        if provider_type == "mock":
            return MockAIProvider()
        elif provider_type == "openai":
            # Placeholder for OpenAI provider
            # from .openai_provider import OpenAIProvider
            # return OpenAIProvider(api_key=settings.OPENAI_API_KEY)
            raise NotImplementedError("OpenAI provider not yet implemented. Use 'mock' for MVP.")
        elif provider_type == "gemini":
            # Placeholder for Gemini provider
            # from .gemini_provider import GeminiProvider
            # return GeminiProvider(api_key=settings.GEMINI_API_KEY)
            raise NotImplementedError("Gemini provider not yet implemented. Use 'mock' for MVP.")
        else:
            raise ValueError(f"Unknown AI provider: {provider_type}")


def get_ai_provider() -> BaseAIProvider:
    """Get AI provider instance"""
    return AIProviderFactory.create_provider()
