# Data Warehouse Entity Relationship Diagram
The Entity Relationship Diagram (ERD) shows how the tables in the data warehouse are organized and connected. It displays the six dimension tables and two fact tables, including their primary keys and foreign keys. The diagram helps us understand how customer, product, order, payment, address, and date information are related. It also shows how the fact tables connect to the dimension tables, making it easier to understand the structure of the warehouse and how data is used for analysis.
## Warehouse ERD

```mermaid
erDiagram
    dim_customers ||--o{ dim_addresses : has
    dim_customers ||--o{ dim_orders : places
    dim_addresses ||--o{ dim_orders : used_for
    dim_dates ||--o{ dim_orders : dated
    dim_categories ||--o{ dim_products : contains
    dim_orders ||--o{ fact_payments : has
    dim_customers ||--o{ fact_sales : relates_to
    dim_orders ||--o{ fact_sales : contains
    dim_products ||--o{ fact_sales : describes
    dim_addresses ||--o{ fact_sales : associated_with
    dim_categories ||--o{ fact_sales : classified_as
            dim_dates ||--o{ fact_sales : recorded_on
```

## Fact Table Grain

- `fact_sales`: Each row represents one order item. It stores the product, quantity, price, discount, and sales amount for that item.
- `fact_payments`: Each row represents one payment record. It stores the payment method, status, amount, and transaction details.

## Warehouse Design Decision

The warehouse uses separate fact tables for sales and payments because they represent different business activities and have different levels of detail. This keeps the records organized and helps prevent duplicated amounts when analysing sales and payments.
