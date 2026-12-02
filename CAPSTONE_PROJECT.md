# ETL Pipeline with Cloud Integration and Reporting
## Capstone Project Documentation

---

## 1. Project Overview

This capstone project involves building a **robust Extract-Transform-Load (ETL) pipeline** integrated with cloud storage and automated reporting capabilities. The system demonstrates real-world data engineering practices using modern tools and cloud technologies.

### Project Scope
- Extract data from multiple sources (CSV files and Azure SQL Server)
- Transform and validate data using pandas
- Load data into SQLite and Azure Blob Storage
- Generate visualization reports
- Distribute reports via email with HTML templates

### Target Audience
This project is designed for students learning:
- Data engineering fundamentals
- Python programming and data manipulation
- Cloud platform integration (Azure)
- ETL pipeline design patterns
- Automation and reporting workflows

---

## 2. Learning Objectives

By completing this project, students will be able to:

1. **Design and implement ETL workflows** that handle multiple data sources
2. **Manipulate and validate data** using pandas and SQL
3. **Integrate with cloud services** (Azure SQL Server, Azure Blob Storage)
4. **Generate automated reports** with visualizations
5. **Implement secure credential management** using environment variables
6. **Create email automation** with SMTP and HTML templates
7. **Apply software engineering best practices** (modular design, error handling, logging)
8. **Deploy and test end-to-end workflows** in production-like environments

---

## 3. Project Requirements

### 3.1 Functional Requirements

#### FR1: Data Extraction
- Extract data from CSV files
- Read data from Azure SQL Server (table or custom query)
- Support multiple data sources and switching between them

#### FR2: Data Transformation
- Normalize column names (lowercase, replace spaces with underscores)
- Parse date columns to datetime format
- Convert numeric columns to appropriate data types
- Handle missing/invalid data gracefully
- Add derived fields (e.g., amount_usd)

#### FR3: Data Loading
- Write transformed data to SQLite database
- Upload data to Azure Blob Storage (CSV format)
- Support multiple tables in SQLite
- Handle data overwrites and appends appropriately

#### FR4: Reporting & Visualization
- Generate statistical summaries of data
- Create visualization charts (histograms, distributions)
- Export reports as HTML with embedded images
- Include data statistics in reports

#### FR5: Email Automation
- Send reports via Gmail SMTP
- Attach report files (HTML, images) to emails
- Use HTML email templates
- Include recipient customization

#### FR6: Configuration Management
- Store all credentials and paths in environment variables
- Support .env files for local development
- Provide clear documentation for each variable

### 3.2 Non-Functional Requirements

#### NFR1: Performance
- Process datasets with 1000+ rows efficiently
- Complete full ETL pipeline in < 30 seconds for sample data

#### NFR2: Reliability
- Handle missing files/invalid data without crashing
- Provide meaningful error messages
- Implement retry logic for cloud operations

#### NFR3: Security
- Never commit credentials to version control
- Use .gitignore to exclude .env files
- Support encrypted connection strings for Azure

#### NFR4: Maintainability
- Modular code structure (separate extractor, transformer, loader)
- Clear function documentation with docstrings
- Consistent naming conventions

#### NFR5: Scalability
- Support different data volumes without code changes
- Allow easy addition of new data sources
- Enable scheduled execution (future enhancement)

---

## 4. System Architecture

### 4.1 Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     Data Sources                            │
│  ┌──────────────────┐         ┌──────────────────────┐     │
│  │  CSV Files       │         │  Azure SQL Server    │     │
│  └──────────────────┘         └──────────────────────┘     │
└──────────────┬──────────────────────────┬──────────────────┘
               │                          │
               └──────────────┬───────────┘
                              │
                         EXTRACTOR
                              │
                    ┌─────────▼─────────┐
                    │   DataFrame       │
                    │   (Raw Data)      │
                    └─────────┬─────────┘
                              │
                        TRANSFORMER
                              │
                    ┌─────────▼──────────┐
                    │   DataFrame        │
                    │   (Cleaned Data)   │
                    └─────────┬──────────┘
                              │
         ┌────────────────────┼────────────────────┐
         │                    │                    │
      LOADER             LOADER                VISUALIZER
         │              (Azure)                   │
    SQLite DB       Blob Storage            Reports (HTML/PNG)
         │                    │                    │
         └────────────────────┼────────────────────┘
                              │
                           EMAILER
                              │
                    ┌─────────▼─────────┐
                    │  Gmail SMTP       │
                    │  (Send Report)    │
                    └───────────────────┘
```

### 4.2 Module Structure

```
etl/
├── __init__.py                 # Package initialization
├── extractor.py               # Data extraction logic
├── transformer.py             # Data transformation logic
├── loader.py                  # SQLite loader
├── azure_loader.py            # Azure Blob Storage loader
├── azure_sql_reader.py        # Azure SQL Server reader
├── viz.py                      # Visualization and reporting
├── emailer.py                 # Email sending functionality
└── templates/
    └── email_template.html    # HTML email template

├── run_etl.py                 # Main ETL orchestrator
├── requirements.txt           # Python dependencies
├── .env.example               # Environment configuration template
└── README.md                  # Setup and usage instructions
```

### 4.3 Data Flow

```
Input (CSV/Azure SQL)
    ↓
[EXTRACT] → Raw DataFrame
    ↓
[TRANSFORM] → Clean DataFrame with proper types
    ↓
├─→ [LOAD SQLite] → Local Database
├─→ [LOAD Azure] → Cloud Storage
    ↓
[VISUALIZE] → Generate Charts & HTML Report
    ↓
[EMAIL] → Send Report via SMTP (Optional)
    ↓
Output: Reports in /reports/, Database, Email
```

---

## 5. Implementation Details

### 5.1 Module Descriptions

#### extractor.py
**Purpose:** Read data from various sources  
**Key Functions:**
- `extract(csv_path)` - Load CSV file into DataFrame

#### transformer.py
**Purpose:** Clean and standardize data  
**Key Functions:**
- `transform(df)` - Normalize columns, parse dates, convert types

#### loader.py
**Purpose:** Persist data to SQLite  
**Key Functions:**
- `load(df, table_name, db_path)` - Write DataFrame to SQLite table

#### azure_loader.py
**Purpose:** Upload data to Azure Blob Storage  
**Key Functions:**
- `load_to_azure(df, connection_string, container_name, blob_name)` - Upload CSV to blob

#### azure_sql_reader.py
**Purpose:** Read data from Azure SQL Server  
**Key Functions:**
- `read_from_azure_sql(...)` - Read entire table from Azure SQL
- `read_from_azure_sql_query(...)` - Execute custom SQL query

#### viz.py
**Purpose:** Generate reports and visualizations  
**Key Functions:**
- `create_report(df, out_dir)` - Generate HTML report with charts

#### emailer.py
**Purpose:** Send reports via email  
**Key Functions:**
- `send_email(...)` - Send email with attachments via Gmail SMTP

#### run_etl.py
**Purpose:** Orchestrate the entire pipeline  
**Key Logic:**
- Load environment configuration
- Execute extraction (CSV or Azure SQL)
- Execute transformation
- Execute loading (SQLite and optionally Azure)
- Generate reports
- Send emails (optional)

### 5.2 Configuration Variables

| Variable | Purpose | Example |
|----------|---------|---------|
| CSV_PATH | Input CSV file path | data/dummy_data.csv |
| DB_PATH | SQLite database path | data/etl.db |
| TABLE_NAME | Target table in SQLite | data |
| REPORT_DIR | Output directory for reports | reports |
| READ_FROM_AZURE_SQL | Enable Azure SQL reading | false |
| AZURE_SQL_SERVER | Azure SQL Server hostname | myserver.database.windows.net |
| AZURE_SQL_DATABASE | Database name | mydatabase |
| AZURE_SQL_USERNAME | SQL user | user@server |
| AZURE_SQL_PASSWORD | SQL password | *** |
| AZURE_SQL_TABLE | Table to read from | SourceTable |
| UPLOAD_TO_AZURE | Enable Blob Storage upload | false |
| AZURE_STORAGE_CONNECTION_STRING | Blob storage connection | DefaultEndpoints... |
| AZURE_CONTAINER_NAME | Blob container name | etl-data |
| SEND_EMAIL | Enable email sending | false |
| SMTP_USER | Gmail address | user@gmail.com |
| SMTP_PASS | Gmail app password | *** |
| TO_ADDRESS | Recipient email | recipient@example.com |

---

## 6. Setup & Installation

### 6.1 Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- (Optional) Azure account with:
  - Azure SQL Server instance
  - Azure Storage Account with Blob container
- (Optional) Gmail account with app-specific password enabled

### 6.2 Installation Steps

```bash
# 1. Clone/navigate to project directory
cd c:\Users\LENOVO\Downloads\project\etl

# 2. Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # On Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment template
copy .env.example .env

# 5. Edit .env with your configuration
# Open .env and update required variables
```

### 6.3 Configuration

#### Local CSV Only (Default)
```bash
# .env file
CSV_PATH=data/dummy_data.csv
DB_PATH=data/etl.db
TABLE_NAME=data
REPORT_DIR=reports
READ_FROM_AZURE_SQL=false
UPLOAD_TO_AZURE=false
SEND_EMAIL=false
```

#### With Azure SQL Source
```bash
READ_FROM_AZURE_SQL=true
AZURE_SQL_SERVER=myserver.database.windows.net
AZURE_SQL_DATABASE=mydatabase
AZURE_SQL_USERNAME=user@myserver
AZURE_SQL_PASSWORD=YourPassword123
AZURE_SQL_TABLE=SourceTable
```

#### With Azure Blob Storage
```bash
UPLOAD_TO_AZURE=true
AZURE_STORAGE_CONNECTION_STRING=DefaultEndpointsProtocol=https;AccountName=mystorageaccount;AccountKey=...;EndpointSuffix=core.windows.net
AZURE_CONTAINER_NAME=etl-data
AZURE_BLOB_NAME=data.csv
```

#### With Email Reporting
```bash
SEND_EMAIL=true
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-specific-password
TO_ADDRESS=recipient@example.com
EMAIL_SUBJECT=Daily ETL Report
```

---

## 7. Usage Guide

### 7.1 Basic Execution

```bash
# Run the complete ETL pipeline
python run_etl.py
```

**Expected Output:**
```
Extracting from CSV...
Transforming...
Loading to SQLite...
Creating report...
Azure upload disabled; set UPLOAD_TO_AZURE=true to upload to Azure Blob Storage
Email sending disabled; set SEND_EMAIL=true to email the report
```

### 7.2 Output Artifacts

After running, the following files are created:

```
data/
├── dummy_data.csv          # Input data
└── etl.db                  # SQLite database with 'data' table

reports/
├── report.html             # HTML report with statistics
└── summary.png             # Chart visualization
```

### 7.3 Python API Usage

```python
from etl.extractor import extract
from etl.transformer import transform
from etl.loader import load
from etl.viz import create_report

# Extract
df = extract('data/dummy_data.csv')

# Transform
df = transform(df)

# Load to SQLite
load(df, 'my_table', 'data/etl.db')

# Generate report
report_path = create_report(df, 'reports')
```

---

## 8. Testing & Validation

### 8.1 Unit Testing Checklist

- [ ] **Extractor**: CSV file loads correctly, handles missing files
- [ ] **Transformer**: Columns normalized, dates parsed, types converted
- [ ] **Loader**: Data written to SQLite, can be queried back
- [ ] **Azure Loader**: Connection strings validated, files uploaded
- [ ] **Azure SQL Reader**: Connection works, data retrieved
- [ ] **Visualizer**: HTML and PNG files generated with content
- [ ] **Emailer**: Email sent successfully with attachments

### 8.2 Integration Testing

Run complete pipeline with all features enabled:

```bash
# Edit .env to enable all features
SET SEND_EMAIL=true
SET UPLOAD_TO_AZURE=true
SET READ_FROM_AZURE_SQL=true

# Execute
python run_etl.py

# Verify outputs:
# - SQLite database created/updated
# - Azure Blob has CSV file
# - Report HTML generated
# - Email received with attachments
```

### 8.3 Error Handling Tests

| Scenario | Expected Behavior |
|----------|-------------------|
| Missing CSV file | ValueError with clear message |
| Invalid email credentials | SMTP authentication error, caught and displayed |
| Azure connection failure | Exception caught, logged, pipeline stops gracefully |
| Invalid data types | Pandas handles with coercion, NaN values preserved |

---

## 9. Expected Outputs

### 9.1 Console Output
```
Extracting from CSV...
Transforming...
Loading to SQLite...
Creating report...
Data uploaded to Azure: etl-data/data.csv
Email sent successfully
```

### 9.2 Report Files

**report.html**
```html
<html>
  <body>
    <h1>ETL Report</h1>
    <table>
      <!-- Statistics from df.describe() -->
    </table>
    <img src='summary.png' />
  </body>
</html>
```

**summary.png**
- Histogram of amount distribution or summary of first rows

### 9.3 Database

**SQLite (data/etl.db)**
```
Table: data
Columns: id, date, amount, category, amount_usd
Rows: All transformed records
```

---

## 10. Extension Ideas (Optional Enhancements)

### 10.1 Beginner Level
- Add more data sources (JSON, XML files)
- Implement data validation with Great Expectations
- Add logging to all modules
- Create unit tests with pytest

### 10.2 Intermediate Level
- Schedule ETL with APScheduler (daily/hourly runs)
- Implement incremental loads (append instead of replace)
- Add data quality checks and alerting
- Create a web dashboard (Flask/Streamlit)

### 10.3 Advanced Level
- Deploy to Azure Functions for serverless execution
- Implement Apache Airflow DAG for orchestration
- Add encryption for sensitive data
- Build CI/CD pipeline with GitHub Actions

---

## 11. Troubleshooting Guide

### Issue: ModuleNotFoundError: No module named 'etl'
**Solution:** Ensure you're running from project root: `cd c:\Users\LENOVO\Downloads\project\etl`

### Issue: FileNotFoundError: CSV not found
**Solution:** Check CSV_PATH in .env file, ensure file exists in specified location

### Issue: Azure authentication failed
**Solution:** Verify connection strings and credentials in .env, check account keys in Azure Portal

### Issue: SMTP authentication error
**Solution:** For Gmail, use app-specific password (not regular password), enable 2FA

### Issue: Permission denied on reports directory
**Solution:** Ensure write permissions on /reports directory, check Windows UAC settings

---

## 12. Project Deliverables

### Required Deliverables
- [x] Complete ETL pipeline implementation
- [x] Support for multiple data sources (CSV, Azure SQL)
- [x] SQLite database storage
- [x] Cloud integration (Azure Blob Storage)
- [x] Automated reporting with visualizations
- [x] Email sending capability
- [x] Comprehensive documentation
- [x] Working code examples

### Code Submission Checklist
- [ ] All .py files follow PEP 8 style guide
- [ ] Functions have docstrings
- [ ] Error handling implemented
- [ ] .env file template provided
- [ ] README with setup instructions
- [ ] No credentials in version control
- [ ] Code tested and working

### Documentation Submission
- [ ] README.md with setup/usage
- [ ] CAPSTONE_PROJECT.md (this document)
- [ ] Inline code comments for complex logic
- [ ] Sample .env.example file

---

## 13. Evaluation Criteria

### Code Quality (30%)
- Modularity and code organization
- Error handling and edge cases
- Following Python best practices
- Code readability and documentation

### Functionality (40%)
- All required features implemented
- ETL pipeline works end-to-end
- Cloud integrations functional
- Email sending working

### Testing & Reliability (15%)
- Tested with sample data
- Handles errors gracefully
- Configuration management
- Reproducible runs

### Documentation (15%)
- Clear setup instructions
- Well-commented code
- Usage examples
- Troubleshooting guide

---

## 14. References & Resources

### Official Documentation
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Azure SDK for Python](https://learn.microsoft.com/en-us/python/azure/)
- [Python SMTP Documentation](https://docs.python.org/3/library/smtplib.html)

### Learning Resources
- ETL Design Patterns
- Data Transformation Best Practices
- Cloud Integration Patterns
- Python Security and Credentials Management

---

## 15. Contact & Support

For questions or issues:
1. Check this documentation
2. Review error messages carefully
3. Check inline code comments
4. Review Azure Portal for cloud service status
5. Consult team lead or instructor

---

**Project Version:** 1.0  
**Last Updated:** May 2026  
**Status:** Ready for Student Submission
