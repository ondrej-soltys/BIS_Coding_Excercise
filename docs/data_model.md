# Data model

Star schema in the gold layer. Grain of the fact table: **one order line**.

```mermaid
erDiagram
    DIM_CUSTOMER ||--o{ FACT_SALES : "places"
    DIM_PRODUCT  ||--o{ FACT_SALES : "sold in"
    DIM_DATE     ||--o{ FACT_SALES : "occurs on"

    FACT_SALES {
        string  invoice_no       "invoice number, C prefix = cancellation"
        int     date_key         FK "yyyyMMdd"
        int     customer_id      FK "-1 = unknown customer"
        string  stock_code       FK "upper-cased"
        int     quantity         "negative for returns"
        double  unit_price       "avg non-zero product price (A1)"
        double  revenue          "quantity x unit_price"
        boolean is_cancellation
        boolean is_non_product   "POST, DOT, fees"
    }

    DIM_CUSTOMER {
        int    customer_id PK "-1 row for unknown"
        string country        "EIRE->Ireland, RSA->South Africa"
    }

    DIM_PRODUCT {
        string stock_code  PK "one row per code"
        string description
        double unit_price     "avg of non-zero prices"
    }

    DIM_DATE {
        int  date_key PK "yyyyMMdd"
        date date
        int  year
        int  month
        int  day
    }
```

## Tables

| Table | One row per | Notes |
|---|---|---|
| fact_sales | order line | revenue = quantity x unit_price |
| dim_customer | customer | -1 = unknown customer |
| dim_product | stock_code | average non-zero price |
| dim_date | day | date_key = yyyyMMdd |
