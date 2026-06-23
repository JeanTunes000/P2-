from fastapi import APIRouter
from app.models.order_model import Order
from app.services.order_service import create_order, list_orders

router = APIRouter()

@router.post("/orders")
async def add_order(order: Order):
    return await create_order(order.dict())

@router.get("/orders")
async def get_orders():
    return await list_orders()