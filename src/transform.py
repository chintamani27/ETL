import pandas as pd


def clean_customers(df):

    df = df.copy()

    df["customer_name"] = (
        df["customer_name"]
        .str.strip()
        .str.title()
    )

    df["city"] = (
        df["city"]
        .str.strip()
        .str.title()
    )

    df["state"] = (
        df["state"]
        .str.strip()
        .str.title()
    )

    df["email"] = (
        df["email"]
        .str.strip()
        .str.lower()
    )

    df = df.drop_duplicates(
        subset=["customer_id"],
        keep="first"
    )

    return df

import pandas as pd


def clean_products(df):

    df = df.copy()

    df["product_name"] = (
        df["product_name"]
        .str.strip()
        .str.title()
    )

    df["category"] = (
        df["category"]
        .str.strip()
        .str.title()
    )

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    df = df.drop_duplicates(
        subset=["product_id"],
        keep="first"
    )

    return df

def clean_orders(df):

    df = df.copy()

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    df["order_status"] = (
        df["order_status"]
        .str.strip()
        .str.title()
    )

    return df

def filter_completed_orders(orders_df):

    completed_orders_df = orders_df[
        orders_df["order_status"] == "Completed"
    ].copy()

    return completed_orders_df

def create_sales_data(
    orders_df,
    products_df
):

    sales_df = orders_df.merge(
        products_df[
            [
                "product_id",
                "product_name",
                "category",
                "price"
            ]
        ],
        on="product_id",
        how="left"
    )

    sales_df["sales_amount"] = (
        sales_df["quantity"]
        * sales_df["price"]
    )

    return sales_df