# Data Quality Documentation
Data quality checks were performed on the retail dataset to identify missing values, duplicate records, invalid data, and inconsistencies. These checks help ensure that the data loaded into the warehouse is reliable and suitable for analysis. Issues identified during the checks were documented, and data was cleaned where appropriate without removing potentially useful records.

## Data Quality Findings
**Customers:** Some customer records had missing email addresses or phone numbers. Duplicate email and phone details were also identified across some customer records. These records were flagged as potential duplicates instead of being deleted.

**Products:** Five products had missing cost prices. These missing values were kept because there was no reliable information available to replace them.

**Addresses:** All 465 address records had missing postal codes. Other required address fields were populated.

**Orders:** Some orders had zero or negative totals, negative item quantities, and future order dates. Some order totals also differed from the calculated values of their order items.

**Payments:** Some payment records had missing transaction references or payment dates. A repeated transaction reference was also identified.

**Order Items:** A few records contained negative quantities, and some order-product combinations appeared more than once.

## Data Cleaning and Handling
Data cleaning was performed during the staging process to improve consistency across the dataset. Text fields were trimmed to remove unnecessary spaces, and email addresses were converted to lowercase. Payment methods, payment statuses, order statuses, and address types were standardized to lowercase. Empty transaction references and postal codes were converted to NULL values. Potential duplicate customer records were flagged for further review rather than deleted. Missing cost prices and other useful records were preserved to avoid losing information.

## Validation Results
After loading and transforming the data, validation checks were performed to confirm that the records were transferred correctly. The row counts in the raw, staging, and analytics layers were checked. Primary keys were checked for uniqueness, and foreign-key relationships were tested to identify orphan records. The dbt test suite also completed successfully, with all 12 tests passing.