from fastapi import Request
from slowapi import Limiter

from src.infrastructure.security.security import Security


async def get_user_id_from(request : Request) -> str:
    token = await Security.get_access_token_from_request(request)
    payload = Security.verify_token(token)
    return payload.sub

def request_limit_exceeded():
    raise 

# Создание экземпляра лимитера
limiter = Limiter(default_limits=[], key_func=request_limit_exceeded)


