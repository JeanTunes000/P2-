from pydantic import BaseModel, Field
from uuid import uuid4

class Order(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    customer_name: str
    product_name: str
    quantity: int
    status: str = "PENDENTE"