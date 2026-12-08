from pyspark.sql import SparkSession

def get_spark_session(app="BIS_CODING_EXCERCISE"):
    return (SparkSession.builder
            .appName(app)
            .master("local[*]")
            .config("spark.driver.bindAddress", "127.0.0.1")
            .config("spark.driver.host", "127.0.0.1")
            .config("spark.sql.shuffle.partitions", "8")
            .config("spark.driver.memory", "4g")
            .getOrCreate())
