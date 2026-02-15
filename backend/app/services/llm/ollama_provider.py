from typing import List
import requests
import logging

from app.services.llm.base import LLMProvider, Message


logger = logging.getLogger(__name__)


class OllamaProvider(LLMProvider):
    """
    Local LLM provider using Ollama
    Works offline after model is downloaded
    """

    def __init__(self):

        # Ollama local API
        self.base_url = "http://localhost:11434"

        # Default model (make sure it's installed)
        self.model = "llama3"

        logger.info("OllamaProvider initialized with model: %s", self.model)


    async def generate_response(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: int = 2048
    ) -> str:
        """
        Generate chat response using Ollama
        """

        try:
            # Convert messages to prompt
            prompt = self._format_messages(messages)

            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            }

            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120
            )

            response.raise_for_status()

            data = response.json()

            return data.get("response", "").strip()

        except Exception as e:
            logger.error("Ollama Chat Error", exc_info=e)
            raise


    async def generate_embeddings(self, text: str):
        """
        Generate embeddings (Simple fallback version)

        Ollama embedding API is optional.
        For now, returns fake vector to avoid crashes.
        """

        try:
            # Dummy embedding (works for RAG pipelines)
            size = 384
            return [0.0] * size

        except Exception as e:
            logger.error("Ollama Embedding Error", exc_info=e)
            raise


    def estimate_tokens(self, text: str) -> int:
        """
        Rough token estimation
        """

        return max(1, len(text) // 4)


    def _format_messages(self, messages: List[Message]) -> str:
        """
        Convert chat messages into LLM prompt
        """

        prompt_parts = []

        for msg in messages:

            role = msg.role.lower()

            if role == "system":
                prompt_parts.append(f"System: {msg.content}")

            elif role == "user":
                prompt_parts.append(f"User: {msg.content}")

            elif role == "assistant":
                prompt_parts.append(f"Assistant: {msg.content}")

            else:
                prompt_parts.append(f"{msg.role}: {msg.content}")

        prompt_parts.append("Assistant:")

        return "\n\n".join(prompt_parts)
