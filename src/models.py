from dataclasses import dataclass


@dataclass(slots=True)
class Click:
    user_id: int
    product_id: int
