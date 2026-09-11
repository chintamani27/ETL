from src.extract import (
    extract_customers,
    extract_products,
    extract_orders,
)

from src.transform import (
    clean_customers,
    clean_products,
    clean_orders,
    filter_completed_orders,
    create_sales_data
)

from src.validate import (
    profile_data,
    validate_customers,
    validate_products,
    validate_orders,
    validate_fact_sales
)

from src.model import (
    create_customer_dimension,
    create_product_dimension,
    create_date_dimension,
    create_fact_sales
)

from src.load import (
    clear_warehouse_tables,
    save_rejected_data,
    save_processed_data,
    load_to_warehouse,
    load_to_warehouse
)


def main():

    # ==========================================
    # 1. EXTRACT
    # ==========================================

    customers_df = extract_customers(
        "data/raw/customers.csv"
    )

    products_df = extract_products(
        "data/raw/products.json"
    )

    orders_df = extract_orders()

    print("\nCUSTOMERS")
    print(customers_df.head())

    print("\nPRODUCTS")
    print(products_df.head())

    print("\nORDERS")
    print(orders_df.head())


    # ==========================================
    # 2. PROFILE RAW DATA
    # ==========================================

    profile_data(
        customers_df,
        "Customers"
    )

    profile_data(
        products_df,
        "Products"
    )

    profile_data(
        orders_df,
        "Orders"
    )


    # ==========================================
    # 3. CLEAN / TRANSFORM
    # ==========================================

    clean_customers_df = clean_customers(
        customers_df
    )

    clean_products_df = clean_products(
        products_df
    )

    clean_orders_df = clean_orders(
        orders_df
    )

    print("\nCLEAN CUSTOMERS")
    print(clean_customers_df)

    print("\nCLEAN PRODUCTS")
    print(clean_products_df)

    print("\nCLEAN ORDERS")
    print(clean_orders_df)


    # ==========================================
    # 4. VALIDATE CUSTOMERS
    # ==========================================

    valid_customers_df, rejected_customers_df = (
        validate_customers(
            clean_customers_df
        )
    )


    # ==========================================
    # 5. VALIDATE PRODUCTS
    # ==========================================

    valid_products_df, rejected_products_df = (
        validate_products(
            clean_products_df
        )
    )


    # ==========================================
    # 6. VALIDATE ORDERS
    # ==========================================

    valid_orders_df, rejected_orders_df = (
        validate_orders(
            clean_orders_df,
            valid_customers_df,
            valid_products_df
        )
    )


    # ==========================================
    # 7. VALIDATION RESULTS
    # ==========================================

    print("\nVALIDATION RESULTS")
    print("-" * 50)

    print(
        f"Customers: "
        f"{len(valid_customers_df)} valid, "
        f"{len(rejected_customers_df)} rejected"
    )

    print(
        f"Products: "
        f"{len(valid_products_df)} valid, "
        f"{len(rejected_products_df)} rejected"
    )

    print(
        f"Orders: "
        f"{len(valid_orders_df)} valid, "
        f"{len(rejected_orders_df)} rejected"
    )


    print("\nREJECTED ORDERS")
    print(rejected_orders_df)


    # ==========================================
    # 8. SAVE REJECTED RECORDS
    # ==========================================

    save_rejected_data(
        rejected_orders_df,
        "data/rejected/rejected_orders.csv"
    )

    completed_orders_df = filter_completed_orders(
        valid_orders_df
    )

    print("\nCOMPLETED ORDERS")
    print(completed_orders_df)

    print(
        f"\nCompleted orders: "
        f"{len(completed_orders_df)}"
    )

    sales_df = create_sales_data(
        completed_orders_df,
        valid_products_df
    )

    print("\nSALES DATA")
    print(sales_df)


    dim_customer = create_customer_dimension(
        valid_customers_df
    )

    dim_product = create_product_dimension(
        valid_products_df
    )

    dim_date = create_date_dimension(
        completed_orders_df
    )


    print("\nDIM CUSTOMER")
    print(dim_customer)

    print("\nDIM PRODUCT")
    print(dim_product)

    print("\nDIM DATE")
    print(dim_date)

    fact_sales = create_fact_sales(
        sales_df,
        dim_customer,
        dim_product,
        dim_date
    )

    print("\nFACT SALES")
    print(fact_sales)

    validate_fact_sales(
        fact_sales
    )

    save_processed_data(
        dim_customer,
        "data/processed/dim_customer.csv"
    )

    save_processed_data(
        dim_product,
        "data/processed/dim_product.csv"
    )

    save_processed_data(
        dim_date,
        "data/processed/dim_date.csv"
    )

    save_processed_data(
        fact_sales,
        "data/processed/fact_sales.csv"
    )

    load_to_warehouse(
        dim_customer,
        "dim_customer"
    )

    load_to_warehouse(
        dim_product,
        "dim_product"
    )

    load_to_warehouse(
        dim_date,
        "dim_date"
    )

    load_to_warehouse(
        fact_sales,
        "fact_sales"
    )

    clear_warehouse_tables()

    load_to_warehouse(
        dim_customer,
        "dim_customer"
    )

    load_to_warehouse(
        dim_product,
        "dim_product"
    )

    load_to_warehouse(
        dim_date,
        "dim_date"
    )

    load_to_warehouse(
        fact_sales,
        "fact_sales"
    )

   

if __name__ == "__main__":
    main()