from fastapi import FastAPI, HTTPException, Body
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from typing import List
import os

from models import UserProfile, UserUpdate, AIProfile

app = FastAPI(title="Zenith User Service")

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGODB_URL)
db = client.zenith_food

@app.post("/users", response_model=UserProfile)
async def create_user(user: UserProfile):
    user_dict = user.dict(exclude={"id"})
    result = await db.users.insert_one(user_dict)
    user.id = str(result.inserted_id)
    return user

@app.get("/users/{user_id}", response_model=UserProfile)
async def get_user(user_id: str):
    user = await db.users.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user["id"] = str(user["_id"])
    return user

@app.patch("/users/{user_id}", response_model=UserProfile)
async def update_user(user_id: str, update: UserUpdate):
    update_data = {k: v for k, v in update.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No update data provided")
    
    # Handle nested AIProfile update
    if "ai_profile" in update_data:
        ai_p = update_data.pop("ai_profile")
        for k, v in ai_p.items():
            update_data[f"ai_profile.{k}"] = v

    result = await db.users.find_one_and_update(
        {"_id": ObjectId(user_id)},
        {"$set": update_data},
        return_document=True
    )
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    result["id"] = str(result["_id"])
    return result

@app.post("/users/{user_id}/analyze-history")
async def analyze_history(user_id: str):
    # Mock AI Profiler: In a real app, this would trigger an AI job
    # to analyze order history and update the AIProfile
    user = await db.users.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Simulate AI updating budget personality based on history
    new_personality = "premium" if len(user.get("order_history", [])) > 5 else "balanced"
    
    await db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"ai_profile.budget_personality": new_personality}}
    )
    
    return {"status": "Analysis Complete", "new_personality": new_personality}

@app.get("/health")
async def health():
    return {"status": "USER_SRV_ACTIVE"}
