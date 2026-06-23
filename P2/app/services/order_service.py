from app.db.mongo import orders_collection
from app.messaging.rabbit import send_rabbit_message
from app.messaging.kafka import send_kafka_event

async def create_order(order: dict):
    await orders_collection.insert_one(order)

    send_rabbit_message(order)
    send_kafka_event(order)

    return order


async def list_orders():
    orders = []
    cursor = orders_collection.find()
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        orders.append(doc)
    return orders