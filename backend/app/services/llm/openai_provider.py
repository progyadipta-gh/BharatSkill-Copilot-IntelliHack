'''from typing import List
import logging

from openai import AsyncOpenAI

from app.config import settings
from app.services.llm.base import LLMProvider, Message

logger = logging.getLogger(__name__)


class OllamaProvider(LLMProvider):

    def __init__(self):

        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is missing")

        # Debug (remove later)
        print("OPENAI KEY LOADED:", settings.OPENAI_API_KEY[:8])

        self.client = AsyncOpenAI(
            api_key=settings.OPENAI_API_KEY
        )

        self.model = settings.LLM_MODEL


    async def generate_response(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: int = 2048
    ) -> str:

        try:
            formatted_messages = [
                {
                    "role": msg.role,
                    "content": msg.content
                }
                for msg in messages
            ]

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=formatted_messages,
                temperature=temperature,
                max_tokens=max_tokens
            )

            return response.choices[0].message.content

        except Exception as e:
            logger.error("OpenAI Chat Error", exc_info=e)
            raise


    async def generate_embeddings(self, text: str):

        try:
            response = await self.client.embeddings.create(
                model=settings.EMBEDDING_MODEL,
                input=text
            )

            return response.data[0].embedding

        except Exception as e:
            logger.error("OpenAI Embedding Error", exc_info=e)
            raise


    def estimate_tokens(self, text: str) -> int:

        return len(text) // 4'''
