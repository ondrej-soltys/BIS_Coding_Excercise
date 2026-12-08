from src.etl.silver import clean_orders, clean_products, clean_customers

ORDER_COLS = ["invoice_no", "stock_code", "quantity", "invoice_date", "customer_id"]

# [AI-assisted] Written with help of Claude (Anthropic).
def test_orders_dedup_dates_and_flags(spark):
    df = spark.createDataFrame([
        ("536365", "84509g", "6", "12/1/2010 8:26", "17850"),
        ("536365", "84509g", "6", "12/1/2010 8:26", "17850"),
        ("C536379", "POST", "-1", "15/5/2011 14:48", None),
    ], ORDER_COLS)
    out = {r.invoice_no: r for r in clean_orders(df).collect()}

    assert len(out) == 2
    assert out["536365"].stock_code == "84509G"
    assert out["C536379"].invoice_ts is not None
    assert out["C536379"].is_cancellation and out["C536379"].is_non_product

# [AI-assisted] Written with help of Claude (Anthropic).
def test_bad_time_gives_null_timestamp(spark):
    df = spark.createDataFrame([("1", "A", "1", "1/11/2011 12:90", "1")], ORDER_COLS)
    assert clean_orders(df).first().invoice_ts is None

# [AI-assisted] Written with help of Claude (Anthropic).
def test_products_one_row_per_code_ignores_zero(spark):
    df = spark.createDataFrame([
        ("85123a", "HEART", "2.0"), ("85123A", "", "4.0"), ("85123A", "HEART", "0"),
    ], ["stock_code", "description", "unit_price"])
    rows = clean_products(df).collect()
    assert len(rows) == 1
    assert rows[0].unit_price == 3.0
    assert rows[0].description == "HEART"

# [AI-assisted] Written with help of Claude (Anthropic).
def test_customers_country_and_null_ids(spark):
    df = spark.createDataFrame([("1", "EIRE"), ("2", "RSA"), (None, "France")],
                               ["customer_id", "country"])
    out = {r.customer_id: r.country for r in clean_customers(df).collect()}
    assert out == {1: "Ireland", 2: "South Africa"}