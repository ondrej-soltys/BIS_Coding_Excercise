from pyspark.sql import functions as F

from pyspark.sql.types import StringType, StructField, StructType


def _all_strings(*cols: str) -> StructType:
    return StructType([StructField(c, StringType(), True) for c in cols])


RAW_SCHEMAS = {
    "customers": _all_strings("CustomerID", "Country"),
    "products": _all_strings("StockCode", "Description", "UnitPrice"),
    "orders": _all_strings("InvoiceNo", "StockCode", "Quantity", "InvoiceDate", "CustomerID"),
}

def understand_data(spark):
    customers_df = load_csv(spark, "../data/customers.csv", "customers")
    orders_df = load_csv(spark, "../data/orders.csv", "orders")
    products_df = load_csv(spark, "../data/products.csv", "products")


    #check distinc number of  ScotckCodes and CustomerIDs
    check_distinct_per_column(products_df, "StockCode", "products")
    check_distinct_per_column(orders_df, "StockCode", "orders")
    check_distinct_per_column(orders_df, "CustomerID", "orders")
    check_distinct_per_column(customers_df, "CustomerID", "customers")

    #check null values in the dataset
    check_nulls_per_column(customers_df, "customers")
    check_nulls_per_column(orders_df, "orders")
    check_nulls_per_column(products_df, "products")

    print("Products key: is StockCode unique?")
    (products_df.groupBy("StockCode")
     .agg(F.count("*").alias("n"), F.countDistinct("UnitPrice").alias("n_prices"),
          F.countDistinct("Description").alias("n_desc"))
     .filter("n > 1").orderBy(F.desc("n")).show(10, False))

    print("Customers: unique? same customer in 2 countries?")
    (customers_df.groupBy("CustomerID").agg(F.countDistinct("Country").alias("n"))
     .filter("n > 1").show(20))

    print("Orders: duplicates")
    print(f"Orders: duplicates: {orders_df.count() - orders_df.dropDuplicates().count()}")
    print("Orders: Quantity")
    print("Orders Quantity < 0 by InvoiceNo prefix:")
    orders_df.filter('Quantity < 0').groupBy(F.substring('InvoiceNo', 1, 1).alias('prefix')).count().show()
    print(f"Orders Quantity = 0: {orders_df.filter('Quantity = 0').count()}")
    print(f"Orders Quantity > 0: {orders_df.filter('Quantity > 0').count()}")
    orders_df.select("Quantity").summary("min", "1%", "50%", "99%", "max").show()

    print("Referential integrity (both directions) does not match:")
    missing_products = orders_df.filter("StockCode IS NOT NULL").join(products_df, "StockCode", "left_anti").count()
    missing_customers = orders_df.filter("CustomerID IS NOT NULL").join(customers_df, "CustomerID", "left_anti").count()

    print(f"Orders with unknown StockCode: {missing_products}")
    print(f"Orders with unknown CustomerID: {missing_customers}")

    print("Non-product stock codes: list codes without digits only")
    orders_df.filter(~F.col("StockCode").rlike(r"^\d{5}")).groupBy("StockCode").count().orderBy(F.desc("count")).show(50)

    print("Product prices: zero, negative, extreme")
    products_df.select("UnitPrice").summary("min", "1%", "50%", "99%", "max").show()



def check_distinct_per_column(data_frame, column_name, data_frame_name):
    print("In dataset: {data_frame_name}, column name {column_name}".format(data_frame_name=data_frame_name, column_name=column_name))
    data_frame.select(F.count("*").alias("rows"), F.countDistinct(column_name).alias(column_name + "_distinct")).show()

def check_nulls_per_column(data_frame, data_frame_name):
    print("In dataset: {data_frame_name}".format(data_frame_name=data_frame_name))
    data_frame.select([F.sum(F.col(c).isNull().cast("int")).alias(c) for c in data_frame.columns]).show()

def load_csv(spark, name, schema):
    print(name)
    df =  spark.read.csv(name, inferSchema="false", header="true", encoding="UTF-8", schema=RAW_SCHEMAS.get(schema))
    print(df.count())
    print(df.printSchema())
    return df