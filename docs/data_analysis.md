# Data Analysis Log – discoveries, issues, doubts and assumptions

## Source
The three CSVs are a split of the public **Online Retail** dataset (UK online gift
shop, Dec 2010 – Dec 2011): https://archive.ics.uci.edu/dataset/352/online+retail
I used AI to identify the dataset and get a better overview of the data.


Profiling code: `src/etl/explore.py` (`./run.sh explore`).

## 1. Keys

| Table     | Column     | Rows    | Distinct |
|-----------|------------|--------:|---------:|
| products  | StockCode  | 5,635   | 3,965 |
| orders    | StockCode  | 541,909 | 4,070 |
| orders    | CustomerID | 541,909 | 4,372 |
| customers | CustomerID | 4,389   | 4,372 |

- StockCode is **not unique** in products.
- CustomerID is **not unique** in customers.
- Orders use more distinct StockCodes than products contain.

## 2. Missing values

| Table     | Column      | Nulls   |
|-----------|-------------|--------:|
| customers | CustomerID  | 9       |
| orders    | CustomerID  | 135,080 |
| products  | Description | 960     |

All other columns are complete.

## 3. Products: several rows per StockCode

| StockCode | rows | distinct prices | distinct descriptions |
|-----------|-----:|----------------:|----------------------:|
| 20713     | 8    | 8               | 7 |
| 23084     | 8    | 8               | 7 |
| 85175     | 7    | 7               | 6 |
| 21830     | 7    | 7               | 6 |
| 23131     | 6    | 6               | 5 |

Every extra row of a StockCode has a different price.

## 4. Customers in two countries

| CustomerID | countries |
|-----------:|----------:|
| 12394 | 2 |
| 12370 | 2 |
| 12417 | 2 |
| 12457 | 2 |
| 12431 | 2 |
| 12429 | 2 |
| 12422 | 2 |
| 12455 | 2 |

The output also shows a NULL group (n = 9): the customers without an ID.

## 5. Orders: duplicates and quantity

- Exact duplicate rows: **5,429**

| Quantity < 0, InvoiceNo prefix | Rows  |
|--------------------------------|------:|
| C                              | 9,288 |
| 5                              | 1,336 |

- Quantity = 0: 0 rows
- Quantity > 0: 531,285 rows
- Quantity percentiles: 1% = -2, median = 3, 99% = 100

## 6. Referential integrity

| Check | Rows |
|-------|-----:|
| Order lines with StockCode not in products | 2,041 |
| Order lines with CustomerID not in customers | 0 |

StockCodes not starting with 5 digits (top values):

| StockCode | Rows |
|-----------|-----:|
| POST | 1,256 |
| DOT | 710 |
| M | 571 |
| C2 | 144 |
| D | 77 |
| S | 63 |
| BANK CHARGES | 37 |
| AMAZONFEE | 34 |
| CRUK | 16 |
| DCGSSGIRL | 13 |
| DCGSSBOY | 11 |
| gift_0001_10 … gift_0001_50 | 34 |
| PADS | 4 |
| B | 3 |
| other DCGS* codes, m | ~20 |

These look like postage, fees, discounts and vouchers rather than products
(interpretation, not checked).

## 7. Product prices

| min | 1%   | median | 99%  |
|----:|-----:|-------:|-----:|
| 0   | 0.04 | 2.55   | 4.95 |

Some products have price 0.

## Found while building the pipeline

These issues were not part of the initial profiling; they showed up while
writing and testing the bronze/silver code.

- CSV files start with a UTF-8 BOM, which ends up in the first column name.
  Removed in bronze.
- Some order StockCodes differ from products only in letter case
  (e.g. `84509g` vs `84509G`). Silver upper-cases both sides.
- One InvoiceDate is day-first (`15/5/2011 14:48`) and one has an invalid time
  (`1/11/2011 12:90`). Silver parses with a fallback format; unparseable rows
  go to quarantine.
- Joining orders to raw products multiplies order lines, because a StockCode
  has several rows. Silver keeps one row per product.

## Decisions

| Issue | Decision |
|-------|----------|
| Duplicate order rows | dropped in silver |
| Cancellations (prefix C) | kept, flagged, count as negative revenue |
| Orders without customer | kept, mapped to customer -1 "Unknown" |
| Customers without ID | dropped |
| Several rows per StockCode | reduced to one row per code |
| Non-product codes | flagged `is_non_product`, excluded from product analytics |
| Price 0 | ignored in price averages |
| EIRE, RSA | renamed to Ireland, South Africa |
