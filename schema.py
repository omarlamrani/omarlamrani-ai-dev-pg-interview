from pydantic import BaseModel
from datetime import date

class PromotionSchema(BaseModel):
    product_name: str
    brand: str
    discount_percentage: int
    promotion_start_date: date
    promotion_end_date: date
    eligible_retailers: list[str]
