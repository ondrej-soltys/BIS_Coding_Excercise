from pathlib import Path
from utils import all_strings

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
LAKE_DIR = DATA_DIR / "lake"
BRONZE_DIR = LAKE_DIR / "bronze"
SILVER_DIR = LAKE_DIR / "silver"
GOLD_DIR = LAKE_DIR / "golden"

RAW_SCHEMAS = {
    "customers": all_strings("CustomerID", "Country"),
    "products": all_strings("StockCode", "Description", "UnitPrice"),
    "orders": all_strings("InvoiceNo", "StockCode", "Quantity", "InvoiceDate", "CustomerID"),
}