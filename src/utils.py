import re
from pyspark.sql.types import StringType, StructField, StructType

def all_strings(*cols: str) -> StructType:
    return StructType([StructField(c, StringType(), True) for c in cols])

def to_snake_case(name: str) -> str:
    name = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)     # StockCode -> Stock_Code
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)    # CustomerID -> Customer_ID
    return name.replace(" ", "_").lower()

def snake_case_columns(df):
    return df.toDF(*[to_snake_case(c) for c in df.columns])

