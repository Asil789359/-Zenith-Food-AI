from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
import httpx
import os
import asyncio
from typing import Dict, Any

app = FastAPI(title="Zenith AI Hyper-Gateway")

# Service URLs from Environment
SERVICES = {
    "auth": os.getenv("AUTH_SERVICE_URL", "http://auth_service:8000"),
    "user": os.getenv("USER_SERVICE_URL", "http://user_service:8000"),
    "restaurant": os.getenv("RESTAURANT_SERVICE_URL", "http://restaurant_service:8000"),
    "order": os.getenv("ORDER_SERVICE_URL", "http://order_service:8000"),
    "payment": os.getenv("PAYMENT_SERVICE_URL", "http://payment_service:8000"),
    "delivery": os.getenv("DELIVERY_SERVICE_URL", "http://delivery_service:8000"),
    "ai": os.getenv("AI_SERVICE_URL", "http://ai_service:8000"),
}

@app.api_route("/{service_path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def gateway_proxy(request: Request, service_path: str):
    # Determine target service from first segment of path
    segments = service_path.split("/")
    service_name = segments[0]
    
    if service_name not in SERVICES:
        raise HTTPException(status_code=404, detail=f"Service {service_name} not found")

    target_url = f"{SERVICES[service_name]}/{'/'.join(segments[1:])}"
    
    # Proxy the request
    async with httpx.AsyncClient() as client:
        method = request.method
        content = await request.body()
        headers = dict(request.headers)
        # Remove host header to avoid issues
        headers.pop("host", None)

        try:
            response = await client.request(
                method,
                target_url,
                params=request.query_params,
                headers=headers,
                content=content,
                timeout=10.0
            )
            return JSONResponse(
                status_code=response.status_code,
                content=response.json() if response.headers.get("content-type") == "application/json" else response.text
            )
        except Exception as e:
            raise HTTPException(status_code=502, detail=f"Error connecting to service: {str(e)}")

@app.get("/aggregate/dashboard")
async def get_dashboard_data(user_id: str):
    """
    Unified endpoint to fetch AI recommendations + nearby restaurants.
    """
    async with httpx.AsyncClient() as client:
        # Concurrent fetching
        rec_task = client.post(f"{SERVICES['ai']}/recommendations", json={
            "user_id": user_id,
            "location": {"lat": 40.7128, "lng": -74.0060}, # Default loc
            "current_weather": "Sunny"
        })
        res_task = client.get(f"{SERVICES['restaurant']}/restaurants")
        
        responses = await asyncio.gather(rec_task, res_task, return_exceptions=True)
        
        return {
            "recommendations": responses[0].json() if not isinstance(responses[0], Exception) else {},
            "restaurants": responses[1].json() if not isinstance(responses[1], Exception) else [],
            "status": "DASHBOARD_SYNC_SUCCESS"
        }

@app.get("/health")
async def health():
    return {"status": "GATEWAY_ALIVE", "environment": os.getenv("NODE_ENV", "production")}
