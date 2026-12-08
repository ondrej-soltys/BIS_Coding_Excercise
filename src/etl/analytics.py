from pyspark.sql import functions as F, Window

# analytics
def top_countries_by_customers(dim_customer, n=10):
    return (dim_customer.filter(F.col("customer_id") != -1)
        .groupBy("country").agg(F.countDistinct("customer_id").alias("customers"))
        .orderBy(F.desc("customers")).limit(n))


def revenue_by_country(fact, dim_customer):
    return (fact.join(dim_customer, "customer_id")
        .groupBy("country").agg(F.round(F.sum("revenue"), 2).alias("revenue"))
        .orderBy(F.desc("revenue")))


def price_vs_volume(fact):
    return (fact.filter(~F.col("is_non_product") & ~F.col("is_cancellation"))
        .groupBy("stock_code", "unit_price").agg(F.sum("quantity").alias("volume"))
        .orderBy("unit_price"))


def top_price_drops(bronze_products, n=3):
    df = (bronze_products
        .withColumn("stock_code", F.upper(F.trim("stock_code")))
        .withColumn("unit_price", F.col("unit_price").cast("double"))
        .filter(F.col("unit_price") > 0)
        .withColumn("version", F.monotonically_increasing_id()))
    w = Window.partitionBy("stock_code").orderBy("version")
    return (df.withColumn("prev_price", F.lag("unit_price").over(w))
        .withColumn("price_drop", F.col("prev_price") - F.col("unit_price"))
        .filter(F.col("price_drop") > 0)
        .orderBy(F.desc("price_drop")).limit(n)
        .select("stock_code", "description", "prev_price", "unit_price", "price_drop"))


def run_analytics(spark, gold_dir, bronze_dir):
    def read(name):
        return spark.read.parquet(f"{gold_dir}/{name}")

    def write(df, name):
        df.write.mode("overwrite").parquet(f"{gold_dir}/{name}")

    dim_customer = read("dim_customer")
    fact = read("fact_sales")

    print("1. Top 10 countries by customers")
    top_countries = top_countries_by_customers(dim_customer)
    write(top_countries, "agg_top_countries_by_customers")
    top_countries.show(truncate=False)

    print("2. Revenue by country")
    revenue = revenue_by_country(fact, dim_customer)
    write(revenue, "agg_revenue_by_country")
    revenue.show(50, truncate=False)

    print("3. Avg unit price vs volume")
    price_volume = price_vs_volume(fact)
    write(price_volume, "agg_price_vs_volume")
    price_volume.show(truncate=False)

    print("4. Top 3 price drops")
    price_drops = top_price_drops(spark.read.parquet(f"{bronze_dir}/products"))
    write(price_drops, "agg_top_price_drops")
    price_drops.show(truncate=False)