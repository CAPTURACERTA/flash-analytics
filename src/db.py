from redis import Redis

from .config import (
    GLOBAL_VIEWS,
    PRODUCT_HASH,
    PRODUCT_RANK,
    USER_HASH,
    USERS_STATUS,
)


def get_db() -> Redis:
    return Redis(host="localhost", port=6379, db=0, decode_responses=True)


def incr_product_view(db: Redis, product_id: int):
    db.hincrby(PRODUCT_HASH(product_id), "views")


def incr_user_clicks(db: Redis, user_id: int):
    db.hincrby(USER_HASH(user_id), "clicks")


def incr_product_rank(db: Redis, product_id: int):
    db.zincrby(PRODUCT_RANK, 1, product_id)


def update_user_online(db: Redis, user_id: int):
    db.sadd(USERS_STATUS, user_id)


def incr_global_views(db: Redis):
    db.incr(GLOBAL_VIEWS)
