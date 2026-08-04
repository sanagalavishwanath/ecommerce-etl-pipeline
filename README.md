# Ecommerce ETL Pipeline

A production-style ETL pipeline built using Python and PostgreSQL.

This project demonstrates how to:
- Extract data from a REST API
- Transform data using business logic
- Load processed data into PostgreSQL
- Organize code using a modular project architecture
- Handle configuration, logging, and error management
This project is a modular ETL (Extract, Transform, Load) pipeline built using Python and PostgreSQL. It extracts product data from the Fake Store API, applies business transformations, and loads the processed data into a PostgreSQL database.

Features
Extract product data from REST API
Save raw JSON locally
Transform product information
Create derived business columns
Save processed JSON
Load processed data into PostgreSQL
Logging support
Environment variable configuration
Modular project architecture
Technologies Used
Python
PostgreSQL
Requests
Psycopg2
Python-dotenv
Logging
Project Structure
project/
│
├── config/
├── database/
├── etl/
├── utils/
├── logs/
├── data/
├── .env.example
├── requirements.txt
└── main.py
ETL Workflow
Fake Store API
        │
        ▼
Extract
        │
        ▼
Raw JSON
        │
        ▼
Transform
        │
        ▼
Processed JSON
        │
        ▼
PostgreSQL
Transformations Performed
Price Category
High Rating
Popular Product
Recommended Product
Discount Eligible
Processing Timestamp
Future Improvements
Docker
Apache Airflow
Bulk Inserts
ON CONFLICT Handling
Unit Tests
AWS Deployment
Author

Viswanath Sanagala