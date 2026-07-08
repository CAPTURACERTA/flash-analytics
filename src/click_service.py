from random import randint

from redis import Redis

from .config import PRODUCTS_IDS_RANGE, USERS_IDS_RANGE
from .db import (
    incr_global_views,
    incr_product_rank,
    incr_product_view,
    incr_user_clicks,
    update_user_online,
)
from .models import Click


class ClickProcessor:
    def __init__(self, db: Redis):
        self.db = db

    def process(self, clicks: list[Click]):
        for click in clicks:
            incr_product_view(self.db, click.product_id)
            incr_product_rank(self.db, click.product_id)

            incr_user_clicks(self.db, click.user_id)
            update_user_online(self.db, click.user_id)

            incr_global_views(self.db)


def generate_clicks(num: int) -> list[Click]:
    clicks = []
    for _ in range(num):
        user_id = randint(1, USERS_IDS_RANGE)
        product_id = randint(1, PRODUCTS_IDS_RANGE)
        clicks.append(Click(user_id=user_id, product_id=product_id))
    return clicks
