from spark import get_spark_session
from analytics import understand_data
from src.bronze import load_bronze
from config import RAW_DIR, LAKE_DIR

def main():
    spark = get_spark_session()
    understand_data(spark)
    load_bronze(spark, str(RAW_DIR /"customers.csv"), "customer", str(LAKE_DIR))
    load_bronze(spark, str(RAW_DIR /"orders.csv"), "orders", str(LAKE_DIR))
    load_bronze(spark, str(RAW_DIR /"products.csv"), "products", str(LAKE_DIR))

if __name__ == '__main__':
    main()