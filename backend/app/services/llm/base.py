from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any

class Message:
    def __init__(self, role: str, content: str):
        self.role = role  # "user", "assistant", "system"
        self.content = content

class LLMProvider(ABC):
    @abstractmethod
    async def generate_response(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: int = 2048
    ) -> str:
        pass
    
    @abstractmethod
    async def generate_embeddings(self, text: str) -> List[float]:
        pass
    
    @abstractmethod
    def estimate_tokens(self, text: str) -> int:
        pass

class LLMResponse:
    def __init__(self, content: str, tokens_used: int, model: str):
        self.content = content
        self.tokens_used = tokens_used
        self.model = model
        self.metadata: Dict[str, Any] = {}
