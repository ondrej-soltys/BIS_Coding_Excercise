from spark import get_spark_session
from analytics import understand_data

def main():
    spark = get_spark_session()
    understand_data(spark)

if __name__ == '__main__':
    main()