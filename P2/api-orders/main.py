from fastapi import FastAPI
from pydantic import BaseModel
from kafka import KafkaProducer
import json

app = FastAPI()

producer = KafkaProducer(
    bootstrap_servers='kafka:29092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

class Order(BaseModel):
    product_id: str
    quantity: int

@app.post("/orders")
def create_order(order: Order):
    producer.send("orders", order.dict())
    return {"status": "ok", "order": order}