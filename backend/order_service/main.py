from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
import os

app = FastAPI(title="Zenith Food Order Service")

# Database configuration
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGODB_URL)
db = client.zenith_food

class OrderItem(BaseModel):
    item_id: str
    name: str
    quantity: int
    price: float

class OrderCreate(BaseModel):
    user_id: str
    restaurant_id: str
    items: List[OrderItem]
    total_amount: float

class OrderResponse(OrderCreate):
    id: str
    status: str

from common.kafka_client import kafka_manager
from common.redis_client import redis_manager

@app.post("/orders", response_model=OrderResponse)
async def create_order(order: OrderCreate):
    order_dict = order.dict()
    order_dict["status"] = "PENDING"
    
    # Persist to DB
    result = await db.orders.insert_one(order_dict)
    order_id = str(result.inserted_id)
    
    # Broadcast event via Kafka
    import time
    await kafka_manager.send_event("ORDER_CREATED", {
        "order_id": order_id,
        "user_id": order.user_id,
        "restaurant_id": order.restaurant_id,
        "total": order.total_amount,
        "timestamp": time.time()
    })
    
    # Cache temporarily
    await redis_manager.set_cache(f"order:{order_id}", order_dict)
    
    return {**order_dict, "id": order_id}

@app.get("/orders/{order_id}", response_model=OrderResponse)
async def get_order(order_id: str):
    from bson import ObjectId
    order = await db.orders.find_one({"_id": ObjectId(order_id)})
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    order["id"] = str(order["_id"])
    return order

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
