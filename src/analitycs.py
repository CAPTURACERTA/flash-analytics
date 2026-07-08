from redis import Redis

from .config import (
    GLOBAL_VIEWS,
    PRODUCT_HASH,
    PRODUCT_RANK,
    USER_HASH,
    USERS_STATUS,
)


def get_top_products(db: Redis):
    return db.zrevrange(PRODUCT_RANK, 0, 2, True)


def get_online_users(db: Redis):
    return db.smembers(USERS_STATUS)


def get_global_views(db: Redis):
    return db.get(GLOBAL_VIEWS)


def get_product_views(db: Redis, product_id: int):
    return db.hget(PRODUCT_HASH(product_id), "views")


def get_user_clicks(db: Redis, user_id: int):
    return db.hget(USER_HASH(user_id), "clicks")
