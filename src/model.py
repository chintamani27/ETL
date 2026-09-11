def create_customer_dimension(customers_df):

    dim_customer = customers_df[
        [
            "customer_id",
            "customer_name",
            "email",
            "city",
            "state"
        ]
    ].copy()

    dim_customer = dim_customer.reset_index(
        drop=True
    )

    dim_customer["customer_key"] = (
        dim_customer.index + 1
    )

    dim_customer = dim_customer[
        [
            "customer_key",
            "customer_id",
            "customer_name",
            "email",
            "city",
            "state"
        ]
    ]

    return dim_customer

def create_product_dimension(products_df):

    dim_product = products_df[
        [
            "product_id",
            "product_name",
            "category",
            "price"
        ]
    ].copy()

    dim_product = dim_product.reset_index(
        drop=True
    )

    dim_product["product_key"] = (
        dim_product.index + 1
    )

    dim_product = dim_product[
        [
            "product_key",
            "product_id",
            "product_name",
            "category",
            "price"
        ]
    ]

    return dim_product

import pandas as pd


def create_date_dimension(orders_df):

    dates = (
        orders_df["order_date"]
        .drop_duplicates()
        .sort_values()
        .reset_index(drop=True)
    )

    dim_date = pd.DataFrame()

    dim_date["full_date"] = dates

    dim_date["date_key"] = (
        dim_date["full_date"]
        .dt.strftime("%Y%m%d")
        .astype(int)
    )

    dim_date["day"] = (
        dim_date["full_date"].dt.day
    )

    dim_date["month"] = (
        dim_date["full_date"].dt.month
    )

    dim_date["year"] = (
        dim_date["full_date"].dt.year
    )

    dim_date = dim_date[
        [
            "date_key",
            "full_date",
            "day",
            "month",
            "year"
        ]
    ]

    return dim_date

def create_fact_sales(
    sales_df,
    dim_customer,
    dim_product,
    dim_date
):

    fact_sales = sales_df.copy()

    # Get customer surrogate key
    fact_sales = fact_sales.merge(
        dim_customer[
            [
                "customer_id",
                "customer_key"
            ]
        ],
        on="customer_id",
        how="left"
    )

    # Get product surrogate key
    fact_sales = fact_sales.merge(
        dim_product[
            [
                "product_id",
                "product_key"
            ]
        ],
        on="product_id",
        how="left"
    )

    # Get date key
    fact_sales = fact_sales.merge(
        dim_date[
            [
                "full_date",
                "date_key"
            ]
        ],
        left_on="order_date",
        right_on="full_date",
        how="left"
    )

    # Create fact table primary key
    fact_sales = fact_sales.reset_index(
        drop=True
    )

    fact_sales["sales_key"] = (
        fact_sales.index + 1
    )

    # Keep only fact table columns
    fact_sales = fact_sales[
        [
            "sales_key",
            "order_id",
            "customer_key",
            "product_key",
            "date_key",
            "quantity",
            "sales_amount"
        ]
    ]

    return fact_sales