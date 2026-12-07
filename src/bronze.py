from pyspark.sql import functions as F
from utils import snake_case_columns

def load_bronze(spark, source_path, table_name, out_dir):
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
       .parquet(f"{out_dir}/bronze/{table_name}"))