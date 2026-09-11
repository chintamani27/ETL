import pandas as pd

from src.database import engine


def extract_customers(file_path):

    customers_df = pd.read_csv(file_path)

    return customers_df


def extract_products(file_path):

    products_df = pd.read_json(file_path)

    return products_df


def extract_orders():

    query = """
        SELECT
            order_id,
            customer_id,
            product_id,
            quantity,
            order_date,
            order_status
        FROM orders
    """

    orders_df = pd.read_sql(
        query,
        engine
    )

    return orders_df