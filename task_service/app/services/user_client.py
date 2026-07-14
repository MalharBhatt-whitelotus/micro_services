from fastapi import HTTPException
import httpx

class UserClient:
    API_BASE = "http://127.0.0.1:8001"
    @staticmethod
    async def validate_user(username: str):
        async with httpx.AsyncClient() as client:
           response = await client.get(f"{UserClient.API_BASE}/user/validate_user",params={"name":username})
           if response.status_code != 200:
                raise HTTPException(status_code=404, detail="User not found.")
        return response    