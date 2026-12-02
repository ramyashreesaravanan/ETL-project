from etl.extractor import extract
from etl.transformer import transform
from etl.loader import load
from etl.viz import create_report
from etl.emailer import send_email
from etl.azure_loader import load_to_azure
from etl.azure_sql_reader import read_from_azure_sql
import os
from dotenv import load_dotenv
from pathlib import Path

def main():
    load_dotenv()
    csv = os.environ.get('CSV_PATH', 'data/dummy_data.csv')
    db = os.environ.get('DB_PATH', 'data/etl.db')
    table = os.environ.get('TABLE_NAME', 'data')
    report_dir = os.environ.get('REPORT_DIR', 'reports')

    # Extract data (from CSV or Azure SQL)
    read_azure_sql = os.environ.get('READ_FROM_AZURE_SQL', 'false').lower() == 'true'
    if read_azure_sql:
        print('Extracting from Azure SQL Server...')
        server = os.environ.get('AZURE_SQL_SERVER')
        database = os.environ.get('AZURE_SQL_DATABASE')
        username = os.environ.get('AZURE_SQL_USERNAME')
        password = os.environ.get('AZURE_SQL_PASSWORD')
        sql_table = os.environ.get('AZURE_SQL_TABLE')
        driver = os.environ.get('AZURE_SQL_DRIVER', 'ODBC Driver 17 for SQL Server')
        df = read_from_azure_sql(server, database, username, password, sql_table, driver)
    else:
        print('Extracting from CSV...')
        df = extract(csv)
    
    print('Transforming...')
    df = transform(df)
    print('Loading to SQLite...')
    load(df, table, db)
    print('Creating report...')
    report = create_report(df, report_dir)

    azure_flag = os.environ.get('UPLOAD_TO_AZURE', 'false').lower() == 'true'
    if azure_flag:
        conn_str = os.environ.get('AZURE_STORAGE_CONNECTION_STRING')
        container = os.environ.get('AZURE_CONTAINER_NAME', 'etl-data')
        blob = os.environ.get('AZURE_BLOB_NAME', 'data.csv')
        load_to_azure(df, conn_str, container, blob)
        print('Azure upload complete')
    else:
        print('Azure upload disabled; set UPLOAD_TO_AZURE=true to upload to Azure Blob Storage')

    send_flag = os.environ.get('SEND_EMAIL', 'false').lower() == 'true'
    if send_flag:
        smtp_user = os.environ.get('SMTP_USER')
        smtp_pass = os.environ.get('SMTP_PASS')
        to = os.environ.get('TO_ADDRESS')
        subject = os.environ.get('EMAIL_SUBJECT', 'ETL Report')
        tpl = os.path.join('etl', 'templates', 'email_template.html')
        body = ''
        try:
            with open(tpl, 'r', encoding='utf-8') as f:
                body = f.read().replace('{{report_name}}', Path(report).name)
        except Exception:
            body = '<p>Please find attached the ETL report.</p>'
        send_email(smtp_user, smtp_pass, to, subject, body, attachments=[report])
        print('Email sent')
    else:
        print('Send disabled; set SEND_EMAIL=true to email the report')

if __name__ == '__main__':
    from pathlib import Path
    main()
