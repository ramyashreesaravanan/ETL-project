# ETL demo

Simple ETL demo using pandas and SQLite, with a small visualization, optional Azure Blob Storage upload, and optional email sending.

Usage

- Install dependencies: `pip install -r requirements.txt`
- Copy `.env.example` to `.env` and fill in your details
- Run locally: `python run_etl.py`

Environment variables (optional)

- `CSV_PATH` - path to CSV (default `data/dummy_data.csv`)
- `DB_PATH` - SQLite DB path (default `data/etl.db`)
- `TABLE_NAME` - table name in SQLite (default `data`)
- `REPORT_DIR` - output directory for reports (default `reports`)

Email Configuration

- `SEND_EMAIL` - set to `true` to send email (default `false`)
- `SMTP_USER` - Gmail address
- `SMTP_PASS` - Gmail app password
- `TO_ADDRESS` - recipient email
- `EMAIL_SUBJECT` - email subject line

Azure Blob Storage Configuration

- `UPLOAD_TO_AZURE` - set to `true` to upload to Azure (default `false`)
- `AZURE_STORAGE_CONNECTION_STRING` - Azure Storage connection string from Azure Portal
- `AZURE_CONTAINER_NAME` - blob container name (default `etl-data`)
- `AZURE_BLOB_NAME` - blob file name (default `data.csv`)

Azure SQL Server Configuration

- `READ_FROM_AZURE_SQL` - set to `true` to read from Azure SQL instead of CSV (default `false`)
- `AZURE_SQL_SERVER` - Azure SQL Server hostname (e.g., `myserver.database.windows.net`)
- `AZURE_SQL_DATABASE` - database name
- `AZURE_SQL_USERNAME` - username (typically `user@servername`)
- `AZURE_SQL_PASSWORD` - password
- `AZURE_SQL_TABLE` - table name to read from
- `AZURE_SQL_DRIVER` - ODBC driver name (default `ODBC Driver 17 for SQL Server`)
- `AZURE_BLOB_NAME` - blob filename (default `data.csv`)

To get Azure credentials:
1. Create an Azure Storage Account
2. Get the connection string from "Access Keys" in Azure Portal
3. Create a blob container
4. Set the env vars and enable `UPLOAD_TO_AZURE=true`
