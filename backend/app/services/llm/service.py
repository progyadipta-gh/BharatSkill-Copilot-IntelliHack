from typing import List, Optional
from app.services.llm.base import LLMProvider, Message, LLMResponse
from app.services.llm.ollama_provider import OllamaProvider
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self, provider: Optional[LLMProvider] = None):
        self.provider = provider or OllamaProvider()
    
    async def chat_completion(
        self,
        messages: List[Message],
        system_prompt: Optional[str] = None,
        temperature: float = settings.TEMPERATURE,
        max_tokens: int = settings.MAX_TOKENS
    ) -> LLMResponse:
        """Generate chat completion with optional system prompt."""
        try:
            # Add system prompt if provided
            if system_prompt:
                messages = [Message("system", system_prompt)] + messages
            
            response_text = await self.provider.generate_response(
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            # Estimate tokens used
            tokens_used = sum(self.provider.estimate_tokens(msg.content) for msg in messages)
            tokens_used += self.provider.estimate_tokens(response_text)
            
            return LLMResponse(
                content=response_text,
                tokens_used=tokens_used,
                model=self.provider.model
            )
        except Exception as e:
            logger.error(f"Chat completion error: {str(e)}")
            raise
    
    async def get_embeddings(self, text: str) -> List[float]:
        """Get embeddings for text."""
        try:
            return await self.provider.generate_embeddings(text)
        except Exception as e:
            logger.error(f"Embedding error: {str(e)}")
            raise
    
    async def generate_summary(self, text: str, language: str = "en") -> str:
        """Generate a summary of text."""
        summary_prompt = f"""Please provide a concise summary of the following text in {language}:

{text}

Summary:"""
        
        messages = [Message("user", summary_prompt)]
        response = await self.chat_completion(
            messages=messages,
            max_tokens=500
        )
        return response.content
    
    async def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text between languages."""
        translation_prompt = f"""Translate the following text from {source_lang} to {target_lang}:

{text}

Translation:"""
        
        messages = [Message("user", translation_prompt)]
        response = await self.chat_completion(
            messages=messages,
            max_tokens=len(text) // 2
        )
        return response.content

# Singleton instance
_llm_service: Optional[LLMService] = None

def get_llm_service() -> LLMService:
    global _llm_service
    if _llm_service is None:
        _llm_service = LLMService()
    return _llm_service
