from pyspark.sql import functions as F
from utils import snake_case_columns

META_COLS = ["ingest_ts", "source_file"]


def prepare(df):
    return snake_case_columns(df).drop(*META_COLS)


def clean_country(df):
    return df.withColumn("country",
        F.when(F.col("country") == "EIRE", "Ireland")
         .when(F.col("country") == "RSA", "South Africa")
         .otherwise(F.col("country")))


def clean_orders(df):
    return (prepare(df).dropDuplicates()
        .withColumn("stock_code", F.upper(F.trim("stock_code")))
        .withColumn("quantity", F.col("quantity").cast("int"))
        .withColumn("customer_id", F.col("customer_id").cast("int"))
        .withColumn("invoice_ts", F.coalesce(
            F.try_to_timestamp("invoice_date", F.lit("M/d/yyyy H:mm")),
            F.try_to_timestamp("invoice_date", F.lit("d/M/yyyy H:mm"))))
        .withColumn("is_cancellation", F.col("invoice_no").startswith("C"))
        .withColumn("is_non_product", ~F.col("stock_code").rlike(r"^\d")))


def clean_products(df):
    df = (prepare(df)
        .withColumn("stock_code", F.upper(F.trim("stock_code")))
        .withColumn("unit_price", F.col("unit_price").cast("double")))
    return df.groupBy("stock_code").agg(
        F.max(F.when(F.col("description") != "", F.col("description"))).alias("description"),
        F.avg(F.when(F.col("unit_price") > 0, F.col("unit_price"))).alias("unit_price"))


def clean_customers(df):
    df = (prepare(df)
        .filter(F.col("customer_id").isNotNull())
        .withColumn("customer_id", F.col("customer_id").cast("int")))
    return clean_country(df).dropDuplicates(["customer_id"])


def load_silver_layer(spark, bronze_dir, silver_dir):
    def read(name):
        return spark.read.parquet(f"{bronze_dir}/{name}")

    def write(df, name):
        df.write.mode("overwrite").parquet(f"{silver_dir}/{name}")

    orders = clean_orders(read("orders"))
    write(orders.filter(F.col("invoice_ts").isNull()), "_quarantine/orders")  # e.g. 12:90
    write(orders.filter(F.col("invoice_ts").isNotNull()), "orders")
    write(clean_products(read("products")), "products")
    write(clean_customers(read("customers")), "customers")