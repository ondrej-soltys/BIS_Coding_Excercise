# Online Retail – medallion ETL with PySpark

Spark pipeline that loads the customers, products and orders CSVs through
Bronze → Silver → Gold layers and answers four analytics questions.

## Requirements
- Python 3.9+
- Java 17 (needed by Spark)

## Quick start
```bash
./run.sh            # setup + tests + pipeline + analytics
```
Or step by step:
```bash
./run.sh setup      # create .venv, install requirements
./run.sh test       # unit tests
./run.sh profile    # data profiling (see docs/data_analysis.md)
./run.sh pipeline   # build bronze, silver, gold
./run.sh analytics  # print and save the 4 answers
./run.sh clean      # remove data/lake
```
Without bash: `python src/main.py [profile|pipeline|analytics|all]` and `pytest tests`.

## Project structure
```
data/raw/            source CSVs
data/lake/           bronze/, silver/, gold/ (Parquet, generated)
docs/                data_analysis.md, data_model.md
src/main.py          entry point
src/config.py        paths
src/utils.py         helpers (snake_case)
src/etl/             bronze, silver, gold, analytics, profiling
tests/               pytest unit tests per layer
```

## Layers
| Layer  | What it does |
|--------|--------------|
| Bronze | Raw CSV → Parquet, strings only, BOM removed, snake_case names, `ingest_ts`, `source_file`, partitioned by `ingest_date` |
| Silver | Typed, deduplicated, dates parsed, codes upper-cased, flags for cancellations and non-product codes, one row per product, bad dates quarantined |
| Gold   | Star schema: `fact_sales`, `dim_customer`, `dim_product`, `dim_date` |
| Analytics | `agg_top_countries_by_customers`, `agg_revenue_by_country`, `agg_price_vs_volume`, `agg_top_price_drops` |

Naming: snake_case, plural entities in bronze/silver, `dim_` / `fact_` / `agg_` prefixes in gold.

## Data model
See [docs/data_model.md](docs/data_model.md).

## Assumptions
See [docs/data_analysis.md](docs/data_analysis.md#assumptions).

## AI usage
Parts of the code and docs were written with help of AI assistance (Claude) and are marked with `[AI-assisted]` comments.