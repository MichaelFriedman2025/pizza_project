from pydantic import BaseModel
from typing import Optional

class Order(BaseModel):

    order_id : str
    special_instructions : Optional[str] = None
    is_delivery : Optional[bool] = None
    quantity : Optional[int] = None
    size : Optional[str] = None
    pizza_type : str
    