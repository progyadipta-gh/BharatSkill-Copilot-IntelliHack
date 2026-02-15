from fastapi import Request, HTTPException, status
from time import time
from collections import defaultdict
import asyncio

class SimpleRateLimiter:
    def __init__(self, requests_per_minute: int = 60):
        self.requests_per_minute = requests_per_minute
        self.requests = defaultdict(list)
    
    async def check_rate_limit(self, identifier: str) -> bool:
        current_time = time()
        minute_ago = current_time - 60
        
        # Clean old requests
        self.requests[identifier] = [
            req_time for req_time in self.requests[identifier]
            if req_time > minute_ago
        ]
        
        # Check limit
        if len(self.requests[identifier]) >= self.requests_per_minute:
            return False
        
        self.requests[identifier].append(current_time)
        return True

rate_limiter = SimpleRateLimiter(requests_per_minute=100)

async def rate_limit_check(request: Request):
    # Use client IP or user ID if authenticated
    identifier = request.client.host if request.client else "unknown"
    
    if not await rate_limiter.check_rate_limit(identifier):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded"
        )
