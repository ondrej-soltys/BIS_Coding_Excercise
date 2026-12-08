from spark import get_spark_session
from explore import understand_data
from src.analytics import run_analytics
from src.bronze import load_bronze_layer
from src.silver import load_silver_layer
from src.gold import load_gold_layer
from config import RAW_DIR, BRONZE_DIR, SILVER_DIR, GOLD_DIR


def main():
    spark = get_spark_session()
    # understand_data(spark)
    # load_bronze_layer(spark, str(RAW_DIR), str(BRONZE_DIR))
    # load_silver_layer(spark, str(BRONZE_DIR),  str(SILVER_DIR))
    # load_gold_layer(spark, str(SILVER_DIR), str(GOLD_DIR), str(BRONZE_DIR))
    # spark.read.parquet(f"{GOLD_DIR}/agg_top_countries_by_customers").show()
    # spark.read.parquet(f"{GOLD_DIR}/agg_revenue_by_country").show()
    # spark.read.parquet(f"{GOLD_DIR}/agg_price_vs_volume").show()
    # spark.read.parquet(f"{GOLD_DIR}/agg_top_price_drops").show()
    run_analytics(spark, str(GOLD_DIR), str(BRONZE_DIR))


if __name__ == '__main__':
    main()