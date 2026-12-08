from spark import get_spark_session
from analytics import understand_data
from src.bronze import load_bronze_layer
from config import RAW_DIR, BRONZE_DIR, SILVER_DIR
from src.silver import load_silver_layer


def main():
    spark = get_spark_session()
    understand_data(spark)
    load_bronze_layer(spark, str(RAW_DIR), str(BRONZE_DIR))
    load_silver_layer(spark, str(BRONZE_DIR),  str(SILVER_DIR))


if __name__ == '__main__':
    main()