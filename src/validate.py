def profile_data(df, dataset_name):

    print(f"\n{'=' * 50}")
    print(f"DATA PROFILE: {dataset_name}")
    print(f"{'=' * 50}")

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())


# =========================================================
# CUSTOMER VALIDATION
# =========================================================

def validate_customers(df):

    invalid_mask = (
        df["customer_id"].isnull()
        | df["customer_name"].isnull()
    )

    valid_df = df[
        ~invalid_mask
    ].copy()

    rejected_df = df[
        invalid_mask
    ].copy()

    return valid_df, rejected_df


# =========================================================
# PRODUCT VALIDATION
# =========================================================

def validate_products(df):

    invalid_mask = (
        df["product_id"].isnull()
        | df["product_name"].isnull()
        | df["price"].isnull()
        | (df["price"] <= 0)
    )

    valid_df = df[
        ~invalid_mask
    ].copy()

    rejected_df = df[
        invalid_mask
    ].copy()

    return valid_df, rejected_df


# =========================================================
# ORDER VALIDATION
# =========================================================

def validate_orders(
    orders_df,
    customers_df,
    products_df
):

    df = orders_df.copy()

    # Get valid customer IDs
    valid_customer_ids = set(
        customers_df["customer_id"]
    )

    # Get valid product IDs
    valid_product_ids = set(
        products_df["product_id"]
    )


    # Create empty rejection reason column
    df["rejection_reason"] = ""


    # -----------------------------------------------------
    # Check order_id
    # -----------------------------------------------------

    df.loc[
        df["order_id"].isnull(),
        "rejection_reason"
    ] += "Missing order_id; "


    # -----------------------------------------------------
    # Check customer_id
    # -----------------------------------------------------

    df.loc[
        df["customer_id"].isnull(),
        "rejection_reason"
    ] += "Missing customer_id; "


    # -----------------------------------------------------
    # Check whether customer exists
    # -----------------------------------------------------

    df.loc[
        df["customer_id"].notnull()
        & ~df["customer_id"].isin(valid_customer_ids),
        "rejection_reason"
    ] += "Invalid customer_id; "


    # -----------------------------------------------------
    # Check product_id
    # -----------------------------------------------------

    df.loc[
        df["product_id"].isnull(),
        "rejection_reason"
    ] += "Missing product_id; "


    # -----------------------------------------------------
    # Check whether product exists
    # -----------------------------------------------------

    df.loc[
        df["product_id"].notnull()
        & ~df["product_id"].isin(valid_product_ids),
        "rejection_reason"
    ] += "Invalid product_id; "


    # -----------------------------------------------------
    # Check quantity
    # -----------------------------------------------------

    df.loc[
        df["quantity"].isnull()
        | (df["quantity"] <= 0),
        "rejection_reason"
    ] += "Invalid quantity; "


    # -----------------------------------------------------
    # Check order date
    # -----------------------------------------------------

    df.loc[
        df["order_date"].isnull(),
        "rejection_reason"
    ] += "Invalid order_date; "


    # -----------------------------------------------------
    # Separate rejected records
    # -----------------------------------------------------

    rejected_df = df[
        df["rejection_reason"] != ""
    ].copy()


    # -----------------------------------------------------
    # Separate valid records
    # -----------------------------------------------------

    valid_df = df[
        df["rejection_reason"] == ""
    ].copy()


    # Valid records don't need rejection_reason
    valid_df = valid_df.drop(
        columns=["rejection_reason"]
    )


    return valid_df, rejected_df


def validate_fact_sales(fact_sales):

    print("\nFACT SALES VALIDATION")
    print("-" * 50)

    print(
        f"Total fact rows: "
        f"{len(fact_sales)}"
    )

    print(
        f"Missing customer keys: "
        f"{fact_sales['customer_key'].isnull().sum()}"
    )

    print(
        f"Missing product keys: "
        f"{fact_sales['product_key'].isnull().sum()}"
    )

    print(
        f"Missing date keys: "
        f"{fact_sales['date_key'].isnull().sum()}"
    )

    print(
        f"Duplicate sales keys: "
        f"{fact_sales['sales_key'].duplicated().sum()}"
    )

    print(
        f"Invalid quantities: "
        f"{(fact_sales['quantity'] <= 0).sum()}"
    )

    print(
        f"Invalid sales amounts: "
        f"{(fact_sales['sales_amount'] <= 0).sum()}"
    )