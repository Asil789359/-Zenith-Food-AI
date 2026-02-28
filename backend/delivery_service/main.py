from fastapi import FastAPI
import asyncio
from common.kafka_client import kafka_manager
import logging

app = FastAPI(title="Zenith Food Delivery Service")
logging.basicConfig(level=logging.INFO)

async def handle_order_created(event):
    order_id = event.get("order_id")
    logging.info(f"ALLOCATING DRIVER FOR ORDER: {order_id}")
    # Simulating allocation logic
    await asyncio.sleep(2)
    logging.info(f"DRIVER ALLOCATED FOR ORDER: {order_id}")

@app.on_event("startup")
async def startup_event():
    # Start background consumer
    asyncio.create_task(kafka_manager.consume_events(
        topic="ORDER_CREATED",
        group_id="delivery_service_group",
        callback=handle_order_created
    ))

@app.get("/health")
async def health():
    return {"status": "DELIVERY_SERVICE_ACTIVE", "kafka_connected": True}
