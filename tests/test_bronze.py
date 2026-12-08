from src.utils import to_snake_case
from src.etl.bronze import load_bronze_table

def test_snake_case():
    assert to_snake_case("CustomerID") == "customer_id"
    assert to_snake_case("StockCode") == "stock_code"
    assert to_snake_case("UnitPrice") == "unit_price"
    assert to_snake_case("InvoiceNo") == "invoice_no"

# [AI-assisted] Written with help of Claude (Anthropic).
def test_bronze_strips_bom_and_adds_metadata(spark, tmp_path):
    csv = tmp_path / "customers.csv"
    csv.write_text("﻿CustomerID,Country\n12345,EIRE\n", encoding="utf-8")
    load_bronze_table(spark, str(csv), "customers", str(tmp_path / "bronze"))
    df = spark.read.parquet(str(tmp_path / "bronze" / "customers"))
    assert "customer_id" in df.columns
    assert {"ingest_ts", "source_file", "ingest_date"} <= set(df.columns)
    assert df.count() == 1