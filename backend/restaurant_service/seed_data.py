import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGODB_URL)
db = client.zenith_food

restaurants = [
    {
        "name": "Zenith Bistro",
        "cuisine_type": "Modern European",
        "location": {"lat": 40.7128, "lng": -74.0060},
        "rating": 4.8,
        "preparation_time": 25,
        "is_active": True,
        "theme_color": "#00f2ff",
        "menu": [
            {"id": "zb-1", "name": "Molecular Pasta", "price": 24.0, "category": "Mains", "description": "Liquid nitrogen infused fettuccine."},
            {"id": "zb-2", "name": "Cyber Salad", "price": 18.0, "category": "Starters", "description": "Neon-dressed greens."}
        ]
    },
    {
        "name": "Aura Sushi",
        "cuisine_type": "Japanese Fusion",
        "location": {"lat": 40.7589, "lng": -73.9851},
        "rating": 4.9,
        "preparation_time": 15,
        "is_active": True,
        "theme_color": "#ff00c8",
        "menu": [
            {"id": "as-1", "name": "Glow Roll", "price": 22.0, "category": "Sushi", "description": "Bioluminescent salmon roll."},
            {"id": "as-2", "name": "Quantum Miso", "price": 8.0, "category": "Soups", "description": "Miso with shifting flavor profiles."}
        ]
    },
    {
        "name": "Future Burger",
        "cuisine_type": "Next-Gen American",
        "location": {"lat": 40.7484, "lng": -73.9857},
        "rating": 4.6,
        "preparation_time": 10,
        "is_active": True,
        "theme_color": "#7000ff",
        "menu": [
            {"id": "fb-1", "name": "Data Burger", "price": 16.0, "category": "Burgers", "description": "Plant-based patty with algorithm-optimized toppings."},
            {"id": "fb-2", "name": "Static Fries", "price": 6.0, "category": "Sides", "description": "Extra crispy lightning-fried potatoes."}
        ]
    }
]

async def seed():
    print("Clearing existing restaurants...")
    await db.restaurants.delete_many({})
    print(f"Seeding {len(restaurants)} restaurants...")
    await db.restaurants.insert_many(restaurants)
    print("Seeding complete!")

if __name__ == "__main__":
    asyncio.run(seed())
