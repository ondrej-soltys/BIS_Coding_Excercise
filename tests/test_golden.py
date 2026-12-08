from datetime import datetime
from src.etl.gold import build_dim_customer, build_dim_date, build_fact_sales

# [AI-assisted] Written with help of Claude (Anthropic).
def test_dim_customer_has_unknown_row(spark):
    df = spark.createDataFrame([(1, "France")], "customer_id int, country string")
    ids = [r.customer_id for r in build_dim_customer(df).collect()]
    assert sorted(ids) == [-1, 1]

# [AI-assisted] Written with help of Claude (Anthropic).
def test_dim_date_one_row_per_day(spark):
    df = spark.createDataFrame([(datetime(2011, 11, 25, 8, 0),), (datetime(2011, 11, 25, 9, 0),)],
                               "invoice_ts timestamp")
    rows = build_dim_date(df).collect()
    assert len(rows) == 1 and rows[0].date_key == 20111125

# [AI-assisted] Written with help of Claude (Anthropic).
def test_fact_revenue_and_unknown_customer(spark):
    orders = spark.createDataFrame(
        [("1", "A", 3, None, datetime(2011, 11, 25), False, False)],
        "invoice_no string, stock_code string, quantity int, customer_id int, "
        "invoice_ts timestamp, is_cancellation boolean, is_non_product boolean")
    products = spark.createDataFrame([("A", "x", 2.5)], "stock_code string, description string, unit_price double")
    rows = build_fact_sales(orders, products).collect()
    assert len(rows) == 1
    assert rows[0].revenue == 7.5
    assert rows[0].customer_id == -1