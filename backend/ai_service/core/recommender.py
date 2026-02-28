from typing import List, Dict, Optional
import random

class MoodRecommender:
    def __init__(self):
        # In a real app, these would be trained model weights
        self.weather_weights = {
            "rainy": ["Comfort", "Spicy", "Soups", "Sourdough"],
            "sunny": ["Healthy", "Salads", "Smoothies", "Sushi"],
            "cold": ["Hot Beverages", "Bakery", "Grill"],
            "default": ["Modern European", "Burgers", "Pizza"]
        }

    def get_recommendations(self, user_profile: Dict, weather: str) -> List[Dict]:
        """
        Rank items based on mood-weather-history synergy.
        """
        weather_key = weather.lower() if weather.lower() in self.weather_weights else "default"
        preferred_categories = self.weather_weights[weather_key]
        
        # Simulated ranking logic
        # High confidence for items matching weather AND user budget personality
        budget = user_profile.get("ai_profile", {}).get("budget_personality", "balanced")
        
        suggestions = [
            {"item": "Cyber Sourdough Pizza", "category": "Comfort", "confidence": 0.98},
            {"item": "Zenith Power Bowl", "category": "Healthy", "confidence": 0.92},
            {"item": "Bioluminescent Sushi Roll", "category": "Sushi", "confidence": 0.89},
            {"item": "Algorithm-Optimized Burger", "category": "Comfort", "confidence": 0.95}
        ]
        
        # Filter and rank based on weather synergy
        ranked = sorted(
            suggestions, 
            key=lambda x: (x["category"] in preferred_categories, x["confidence"]), 
            reverse=True
        )
        
        return ranked[:3]
