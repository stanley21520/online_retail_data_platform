
# Data Platform Architecture

The project starts with retail data stored in Supabase. Python extracts the data and transfers it into a local PostgreSQL data warehouse. dbt then cleans and organizes the data into staging models, dimension tables, and fact tables. Finally, SQL is used to analyse the data and answer business questions.

## Data Platform Architecture

```mermaid
flowchart TD
    A[Supabase Source Database] --> B[Python Extraction Pipeline]
    B --> C[Raw Schema - PostgreSQL]
    C --> D[dbt Staging Models]
    D --> E[dbt Dimension and Fact Tables]
    E --> F[SQL Business Analysis]
    F --> G[Business Insights and Reports]
```
