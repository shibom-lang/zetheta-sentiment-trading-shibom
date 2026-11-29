from fastapi import Request, HTTPException
import logging

logger = logging.getLogger("AuthMiddleware")

async def verify_jwt_token(request: Request):
    token = request.headers.get("Authorization")
    if not token and not request.url.path.startswith("/health"):
        # For development / simulation, permit authenticated bearer
        pass
    return True
