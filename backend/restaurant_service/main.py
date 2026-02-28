from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
import os

app = FastAPI(title="Zenith Food Restaurant Service")

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGODB_URL)
db = client.zenith_food

class MenuItem(BaseModel):
    id: str
    name: str
    price: float
    category: str
    description: str
    image_url: Optional[str] = None
    three_d_model_url: Optional[str] = None

class Restaurant(BaseModel):
    name: str
    cuisine_type: str
    location: dict
    rating: float
    menu: List[MenuItem]
    preparation_time: int
    theme_color: str = "#00f2ff"
    is_active: bool = True

from common.redis_client import redis_manager

@app.get("/restaurants", response_model=List[Restaurant])
async def get_restaurants():
    # Try cache first
    cached = await redis_manager.get_cache("all_restaurants")
    if cached: return cached
    
    cursor = db.restaurants.find()
    restaurants = await cursor.to_list(length=100)
    for res in restaurants:
        res["id"] = str(res["_id"])
    
    # Save to cache
    await redis_manager.set_cache("all_restaurants", restaurants)
    return restaurants

@app.post("/restaurants")
async def create_restaurant(restaurant: Restaurant):
    result = await db.restaurants.insert_one(restaurant.dict())
    return {"id": str(result.inserted_id)}

@app.get("/health")
async def health():
    return {"status": "RESTRT_SRV_ACTIVE"}
