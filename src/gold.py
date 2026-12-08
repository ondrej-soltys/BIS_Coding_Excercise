from pyspark.sql import functions as F, Window


# dimensions
def build_dim_customer(customers):
    # add Unknown row
    unknown = customers.sparkSession.createDataFrame(
        [(-1, "Unknown")], "customer_id int, country string")
    return customers.select("customer_id", "country").unionByName(unknown)


def build_dim_product(products):
    return products.select("stock_code", "description", "unit_price")


def build_dim_date(orders):
    return (orders.select(F.to_date("invoice_ts").alias("date")).distinct()
        .withColumn("date_key", F.date_format("date", "yyyyMMdd").cast("int"))
        .withColumn("year", F.year("date"))
        .withColumn("month", F.month("date"))
        .withColumn("day", F.dayofmonth("date")))


# fact
def build_fact_sales(orders, products):
    return (orders
        .join(products.select("stock_code", "unit_price"), "stock_code", "left")
        .withColumn("customer_id", F.coalesce("customer_id", F.lit(-1)))
        .withColumn("date_key", F.date_format("invoice_ts", "yyyyMMdd").cast("int"))
        .withColumn("revenue", F.col("quantity") * F.col("unit_price"))
        .select("invoice_no", "date_key", "customer_id", "stock_code", "quantity",
                "unit_price", "revenue", "is_cancellation", "is_non_product"))


def load_gold_layer(spark, silver_dir, gold_dir, bronze_dir):
    def read(name):
        return spark.read.parquet(f"{silver_dir}/{name}")

    def write(df, name):
        df.write.mode("overwrite").parquet(f"{gold_dir}/{name}")

    orders, products, customers = read("orders"), read("products"), read("customers")

    dim_customer = build_dim_customer(customers)
    fact = build_fact_sales(orders, products)

    write(dim_customer, "dim_customer")
    write(build_dim_product(products), "dim_product")
    write(build_dim_date(orders), "dim_date")
    write(fact, "fact_sales")