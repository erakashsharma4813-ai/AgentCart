from abc import ABC, abstractmethod
from typing import Dict, Any, List


class BaseAIProvider(ABC):
    """Base class for AI providers"""

    def __init__(self, api_key: str = None):
        self.api_key = api_key

    @abstractmethod
    async def generate_text(self, prompt: str, **kwargs) -> str:
        """Generate text based on prompt"""
        pass

    @abstractmethod
    async def generate_listing_content(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate product listing content"""
        pass

    @abstractmethod
    async def generate_instagram_content(
        self, products_data: List[Dict[str, Any]], context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate Instagram post content from product context, user prompt, or both"""
        pass

    @abstractmethod
    async def validate_product(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate product data"""
        pass
