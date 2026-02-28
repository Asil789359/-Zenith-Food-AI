from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime

class AIProfile(BaseModel):
    weather_pref: Dict[str, float] = Field(default_factory=lambda: {"rainy": 0.5, "sunny": 0.5})
    time_of_day_patterns: Dict[str, List[float]] = Field(default_factory=lambda: {"morning": [], "afternoon": [], "evening": [], "night": []})
    budget_personality: str = "balanced" # low, balanced, premium
    mood_triggers: Dict[str, List[str]] = Field(default_factory=dict)

class UserProfile(BaseModel):
    id: Optional[str] = None
    email: str
    name: str
    location: Optional[Dict[str, float]] = None
    order_history: List[str] = []
    ai_profile: AIProfile = Field(default_factory=AIProfile)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class UserUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[Dict[str, float]] = None
    ai_profile: Optional[AIProfile] = None
