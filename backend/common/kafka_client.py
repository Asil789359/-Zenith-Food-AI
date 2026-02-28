import os
import json
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from typing import Optional, Any
import asyncio

class KafkaManager:
    def __init__(self):
        self.bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
        self.producer: Optional[AIOKafkaProducer] = None

    async def start_producer(self):
        if not self.producer:
            self.producer = AIOKafkaProducer(bootstrap_servers=self.bootstrap_servers)
            await self.producer.start()

    async def stop_producer(self):
        if self.producer:
            await self.producer.stop()
            self.producer = None

    async def send_event(self, topic: str, message: Any):
        if not self.producer: await self.start_producer()
        await self.producer.send_and_wait(topic, json.dumps(message).encode('utf-8'))

    async def consume_events(self, topic: str, group_id: str, callback):
        consumer = AIOKafkaConsumer(
            topic,
            bootstrap_servers=self.bootstrap_servers,
            group_id=group_id,
            auto_offset_reset='earliest'
        )
        await consumer.start()
        try:
            async for msg in consumer:
                event_data = json.loads(msg.value.decode('utf-8'))
                await callback(event_data)
        finally:
            await consumer.stop()

kafka_manager = KafkaManager()
