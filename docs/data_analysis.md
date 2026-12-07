# Data Analysis Log – discoveries, issues, doubts and assumptions

- I used AI to check with what kind of data I am dealing with for a better overview: https://archive.ics.uci.edu/dataset/352/online+retail

# Different number of StockCodes in orders and products
In data_frame: products, column name StockCode

|rows|StockCode_distinct|
|---:|---|
|5635|              3965|

In data_frame: orders, column name StockCode

|  rows|StockCode_distinct|
|---:|---|
|541909|              4070|

# Same number of distinct customers in orders and customer table
In data_frame: orders, column name CustomerID

|  rows|CustomerID_distinct|
|---:|---|
|541909|               4372|


In data_frame: customers, column name CustomerID

|rows|CustomerID_distinct|
|---:|---|
|4389|               4372|

# Null values in datasets

In dataset: customers

|CustomerID|Country|
|---:|---|
|         9|      0|


In dataset: orders

|InvoiceNo|StockCode|Quantity|InvoiceDate|CustomerID|
|---:|---|---|---|---|
|        0|        0|       0|          0|    135080|


In dataset: products

|StockCode|Description|UnitPrice|
|---:|---|---|
|        0|        960|        0|

Products key: is StockCode unique?

|StockCode|n  |n_prices|n_desc|
|---:|---|---|---|
|20713    |8  |8       |7     |
|23084    |8  |8       |7     |
|85175    |7  |7       |6     |
|21830    |7  |7       |6     |
|23131    |6  |6       |5     |
|21181    |6  |6       |5     |
|23343    |5  |5       |5     |
|37327    |5  |5       |4     |
|72807A   |5  |5       |5     |
|22501    |5  |5       |4     |


Customers: unique? same customer in 2 countries?


|CustomerID|  n|
|---:|---|
|     12394|  2|
|     12370|  2|
|     12417|  2|
|      NULL|  9|
|     12457|  2|
|     12431|  2|
|     12429|  2|
|     12422|  2|
|     12455|  2|


Orders: duplicates
Orders: duplicates: 5429
Orders: Quantity
Orders Quantity < 0 by InvoiceNo prefix:


|prefix|count|
|---:|---|
|     5| 1336|
|     C| 9288|


Orders Quantity = 0: 0
Orders Quantity > 0: 531285


|summary|Quantity|
|---:|---|
|    min|      -1|
|     1%|    -2.0|
|    50%|     3.0|
|    99%|   100.0|
|    max|     992|


Referential integrity (both directions) does not match:
Orders with unknown StockCode: 2041
Orders with unknown CustomerID: 0
Non-product stock codes: list codes without digits only


|   StockCode|count|
|---:|---|
|        POST| 1256|
|         DOT|  710|
|           M|  571|
|          C2|  144|
|           D|   77|
|           S|   63|
|BANK CHARGES|   37|
|   AMAZONFEE|   34|
|        CRUK|   16|
|   DCGSSGIRL|   13|
|    DCGSSBOY|   11|
|gift_0001_20|   10|
|gift_0001_10|    9|
|gift_0001_30|    8|
|    DCGS0003|    5|
|gift_0001_50|    4|
|        PADS|    4|
|           B|    3|
|gift_0001_40|    3|
|    DCGS0070|    2|
|    DCGS0076|    2|
|    DCGS0069|    2|
|    DCGS0067|    1|
|    DCGS0004|    1|
|    DCGS0055|    1|
|   DCGS0066P|    1|
|    DCGS0073|    1|
|    DCGS0068|    1|
|    DCGS0071|    1|
|    DCGS0074|    1|
|           m|    1|
|    DCGS0057|    1|
|    DCGS0072|    1|


Product prices: zero, negative, extreme


|summary|UnitPrice|
|---:|---|
|    min|        0|
|     1%|     0.04|
|    50%|     2.55|
|    99%|     4.95|
|    max|        5|

