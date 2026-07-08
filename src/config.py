USERS_IDS_RANGE = 100
PRODUCTS_IDS_RANGE = 100

# ---


def USER_HASH(user_id: int):
    return f"users:{user_id}"


def PRODUCT_HASH(product_id: int):
    return f"products:{product_id}"


PRODUCT_RANK = "products:rank:views"
USERS_RANK = "users:rank:views"
USERS_STATUS = "users:status"
GLOBAL_VIEWS = "global:views"
