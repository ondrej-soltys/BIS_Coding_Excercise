import argparse
from spark import get_spark_session
from etl.analytics import run_analytics
from config import BRONZE_DIR, GOLD_DIR, SILVER_DIR, RAW_DIR
from etl.bronze import load_bronze_layer
from etl.silver import load_silver_layer
from etl.gold import load_gold_layer
from etl.explore import understand_data


def run_pipeline(spark):
    load_bronze_layer(spark, str(RAW_DIR), str(BRONZE_DIR))
    load_silver_layer(spark, str(BRONZE_DIR), str(SILVER_DIR))
    load_gold_layer(spark, str(SILVER_DIR), str(GOLD_DIR), str(BRONZE_DIR))


def main():
    parser = argparse.ArgumentParser(description="Online retail ETL")
    parser.add_argument("step", nargs="?", default="all",
                        choices=["explore", "pipeline", "analytics", "all"])
    step = parser.parse_args().step

    spark = get_spark_session()
    try:
        if step == "explore":
            understand_data(spark)
        if step in ("pipeline", "all"):
            run_pipeline(spark)
        if step in ("analytics", "all"):
            run_analytics(spark, str(GOLD_DIR), str(BRONZE_DIR))
    finally:
        spark.stop()




if __name__ == '__main__':
    main()