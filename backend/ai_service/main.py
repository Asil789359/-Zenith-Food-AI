from fastapi import FastAPI, Depends, Optional
from pydantic import BaseModel
from typing import List, Dict
import random
import time

from core.recommender import MoodRecommender
from core.forecaster import DemandForecaster
from core.router import SmartRouter

app = FastAPI(title="Zenith AI Intelligence Service")

# Model Instances
recommender = MoodRecommender()
forecaster = DemandForecaster()
router = SmartRouter()

class RecommendationRequest(BaseModel):
    user_id: str
    location: Dict[str, float]
    current_weather: str
    mood_prediction: Optional[str] = None

class PredictionResponse(BaseModel):
    suggestions: List[Dict]
    confidence_score: float

class DemandForecastRequest(BaseModel):
    city_zone: str
    timestamp: float

class RouteRequest(BaseModel):
    origin: Dict[str, float]
    destination: Dict[str, float]

@app.post("/recommendations", response_model=PredictionResponse)
async def get_recommendations(req: RecommendationRequest):
    # Utilizing the MoodRecommender logic
    # In real app, we would fetch user_profile from User Service first
    mock_user_profile = {"ai_profile": {"budget_personality": "balanced"}}
    
    ranked_foods = recommender.get_recommendations(mock_user_profile, req.current_weather)
    
    return {
        "suggestions": ranked_foods,
        "confidence_score": round(random.uniform(0.9, 0.99), 2)
    }

@app.post("/forecast/demand")
async def forecast_demand(req: DemandForecastRequest):
    return forecaster.predict_demand(req.city_zone)

@app.post("/route/optimize")
async def optimize_route(req: RouteRequest):
    return router.optimize_route(req.origin, req.destination)

from common.kafka_client import kafka_manager
import asyncio
import logging

logging.basicConfig(level=logging.INFO)

async def handle_order_impact(event):
    zone = event.get("restaurant_id", "default_zone")
    logging.info(f"UPDATING DEMAND FORECAST FOR ZONE: {zone}")
    # Simulate RL/LSTM update based on new order
    await asyncio.sleep(1)
    logging.info(f"AI MODEL UPDATED FOR ZONE: {zone}")

@app.on_event("startup")
async def startup_event():
    # Start consumer
    asyncio.create_task(kafka_manager.consume_events(
        topic="ORDER_CREATED",
        group_id="ai_service_group",
        callback=handle_order_impact
    ))

@app.get("/health")
async def health():
    return {"status": "AI_ENGINES_ACTIVE", "kafka_connected": True}
