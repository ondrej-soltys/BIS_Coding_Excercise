import sys
from pathlib import Path
import pytest
from pyspark.sql import SparkSession

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

# [AI-assisted] Written with help of Claude (Anthropic).
@pytest.fixture(scope="session")
def spark():
    s = (SparkSession.builder
         .master("local[1]")
         .appName("tests")
         .config("spark.driver.host", "127.0.0.1")
         .config("spark.driver.bindAddress", "127.0.0.1")
         .getOrCreate())
    yield s
    s.stop()