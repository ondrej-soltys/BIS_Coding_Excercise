from pyspark.sql import functions as F
from utils import snake_case_columns

TABLES = ["customers", "orders", "products"]

def load_bronze_table(spark, source_path, table_name, out_dir):
    df = (spark.read.option("header", True)
          .option("inferSchema", False)          # keep raw text
          .csv(source_path))
    df = df.toDF(*[c.replace("﻿", "").strip() for c in df.columns])
    df = snake_case_columns(df)
    df = (df.withColumn("ingest_ts", F.current_timestamp())
            .withColumn("source_file", F.input_file_name())
            .withColumn("ingest_date", F.current_date()))
    (df.write.mode("append")                       # orders arrive hourly -> append
       .partitionBy("ingest_date")
       .parquet(f"{out_dir}/{table_name}"))

def load_bronze_layer(spark, raw_dir, bronze_dir):
    for name in TABLES:
        load_bronze_table(spark, f"{raw_dir}/{name}.csv", name, bronze_dir)