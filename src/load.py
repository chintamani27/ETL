import os
from src.database import engine
from sqlalchemy import text

def save_rejected_data(
    df,
    file_path
):

    if df.empty:
        print("\nNo rejected records to save.")
        return

    os.makedirs(
        os.path.dirname(file_path),
        exist_ok=True
    )

    df.to_csv(
        file_path,
        index=False
    )

    print(
        f"\nRejected records saved to: "
        f"{file_path}"
    )


def save_processed_data(
    df,
    file_path
):

    os.makedirs(
        os.path.dirname(file_path),
        exist_ok=True
    )

    df.to_csv(
        file_path,
        index=False
    )

    print(
        f"Processed data saved to: "
        f"{file_path}"
    )


def load_to_warehouse(
    df,
    table_name
):

    df.to_sql(
        table_name,
        engine,
        schema="warehouse",
        if_exists="append",
        index=False
    )

    print(
        f"Loaded {len(df)} rows into "
        f"warehouse.{table_name}"
    )

def clear_warehouse_tables():

    with engine.begin() as connection:

        connection.execute(
            text(
                "TRUNCATE TABLE "
                "warehouse.fact_sales, "
                "warehouse.dim_customer, "
                "warehouse.dim_product, "
                "warehouse.dim_date "
                "RESTART IDENTITY CASCADE;"
            )
        )

    print(
        "Warehouse tables cleared."
    )