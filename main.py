from src.analitycs import (
    get_global_views,
    get_online_users,
    get_product_views,
    get_top_products,
    get_user_clicks,
)
from src.click_service import ClickProcessor, generate_clicks
from src.db import get_db


def main():
    # exemplo de workflow de processamento de cliques

    cp = ClickProcessor(get_db())
    cp.process(generate_clicks(100))
    print("Top Products:", get_top_products(get_db()))
    print("Online Users:", get_online_users(get_db()))
    print("Global Views:", get_global_views(get_db()))
    print("Product Views (ID 1):", get_product_views(get_db(), 1))
    print("User Clicks (ID 1):", get_user_clicks(get_db(), 1))


if __name__ == "__main__":
    main()
