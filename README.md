# online_retail_data_platform

Group capstone project: Online Retail Data Platform using Python, PostgreSQL and dbt.

## Project Overview



This project involves building an online retail data platform that collects and processes data from a retail      database. Python is used to extract and load data into a PostgreSQL data warehouse, while dbt transforms the data into structured tables for analysis. The platform helps organize retail information and makes it easier to generate useful business insights.







## Project Objectives



1. To extract data from the retail database using Python.
2. To load and store the extracted data in a PostgreSQL data warehouse.
3. To perform data quality checks to identify missing, duplicate, or inconsistent records.
4. To transform raw data into organized tables using dbt.
5. To use SQL queries to answer important retail business questions.









## Technology Stack



* **Python:** Used for extracting and loading data.
* **PostgreSQL:** Used for database storage and data warehousing.
* **dbt:** Used for transforming and testing data.
* **SQL:** Used for querying and analysing data.
* **VS Code:** Used for writing and managing project code.
* **PowerShell:** Used for running commands and Python scripts.







## System Architecture



The project follows a data pipeline that starts from Supabase, where the original retail data is stored. Python extracts the data and loads it into a local PostgreSQL data warehouse. dbt then transforms the raw data into structured models, which are used for analytics and business reporting.



**Data Flow:**



Supabase → Python → PostgreSQL → dbt → Analytics







## Database Structure



The source database contains seven tables:



- addresses

- categories

- customers

- order_items

- orders

- payments

- products



## Data Extraction and Loading



Python connects to the Supabase source database and extracts data from the seven retail tables. The extracted data is then loaded into the local PostgreSQL data warehouse under the raw schema. The pipeline supports full and incremental extraction, processes large tables in batches, and uses logging and retries to handle errors.







## dbt Transformations



dbt takes the raw data stored in PostgreSQL and transforms it into organized staging models, fact tables, and dimension tables. It also helps us test data quality and build reliable datasets for business analysis.







## Data Quality and Testing



Missing values need to be checked because they can affect data accuracy, reports, and business decisions. Duplicate records must also be identified to prevent double-counting sales and creating repeated customer records.

Invalid or inconsistent data must be checked because incorrect information can affect records, produce misleading reports, and lead to poor business decisions that may cause financial losses.





## Business Analysis



1. **Monthly Revenue Comparison:** This helps the business identify whether sales are increasing or decreasing compared with the previous month so that improvements can be made.



2. **Top Five Products:** This helps identify the best-selling products so the business can improve stock availability and manage supplies.



3. **Customer Lifetime Value:** This helps identify valuable and consistent customers who may qualify for discounts, rewards, or loyalty programmes.



4. **Payment Success Rate:** This helps the business understand which payment methods are most successful and reliable, allowing it to improve the payment experience.



5. **New vs Returning Customers:** This helps the business monitor customer growth, understand customer retention, and identify whether more customers are returning to make purchases.







## Installation and Setup



To run this project, Python, PostgreSQL, dbt, and a code editor such as VS Code need to be installed. The required Python packages must also be installed using the project's requirements.txt file. Database connection details must be configured in the environment file before running the extraction pipeline.







## How to Run the Project



Activate the Python virtual environment:

.\.venv\Scripts\Activate.ps1

Install the required python packages:

pip install -r requirements.txt



Configure the database connection details.



Test the database connections:



python -c "from src.database import test_connections; test_connections()"



Run the Python extraction pipeline:



python -m src.extract

Run the dbt connection check:


dbt debug --project-dir .\retail_dbt



Load the dbt seed:



dbt seed --project-dir .\retail_dbt



Run the dbt models:



dbt run --project-dir .\retail_dbt



Run the dbt tests:



dbt test --project-dir .\retail_dbt



Generate dbt documentation:



dbt docs generate --project-dir .\retail_dbt







## Team Members

Ojo Emmanuel Osasere

