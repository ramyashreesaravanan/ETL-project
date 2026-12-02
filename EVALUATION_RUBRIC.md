# ETL Capstone Project - Evaluation Rubric

## Grading Scale
- **4 (Excellent):** Exceeds requirements, well-implemented, fully functional
- **3 (Good):** Meets all requirements, minor issues, functional
- **2 (Satisfactory):** Meets most requirements, some issues, mostly functional
- **1 (Needs Work):** Missing key requirements, significant issues, partially functional
- **0 (Not Submitted):** No submission or completely non-functional

---

## 1. Code Quality (30 points / 30%)

### 1.1 Code Organization & Structure (5 points)
- **4:** Excellent modular design with clear separation of concerns. Each module has single responsibility.
- **3:** Good structure with separate modules for extraction, transformation, loading, etc.
- **2:** Acceptable organization but some functions are overly complex or in wrong modules.
- **1:** Poor organization, many functions in one file or illogical grouping.
- **0:** No discernible organization.

**Rubric Points:** ___/5

### 1.2 Code Style & Readability (5 points)
- **4:** Follows PEP 8 consistently. Variable names are meaningful. Code is highly readable.
- **3:** Mostly follows PEP 8. Generally good naming conventions. Readable code.
- **2:** Some PEP 8 violations. Inconsistent naming. Somewhat readable.
- **1:** Frequent PEP 8 violations. Poor naming. Difficult to read.
- **0:** Does not follow any conventions. Unreadable.

**Rubric Points:** ___/5

### 1.3 Documentation (5 points)
- **4:** Comprehensive docstrings for all functions/classes. Inline comments explain complex logic. Type hints present.
- **3:** Most functions have docstrings. Comments for complex sections. Some type hints.
- **2:** Some function documentation. Minimal comments. Few type hints.
- **1:** Rarely documented. Few comments. No type hints.
- **0:** No documentation.

**Rubric Points:** ___/5

### 1.4 Error Handling (5 points)
- **4:** Comprehensive try-catch blocks. Meaningful error messages. Graceful degradation.
- **3:** Good error handling for main operations. Clear error messages.
- **2:** Basic error handling. Some error messages unclear.
- **1:** Minimal error handling. Poor error messages.
- **0:** No error handling or crashes on invalid input.

**Rubric Points:** ___/5

### 1.5 DRY Principle & Code Reuse (5 points)
- **4:** No code duplication. Well-extracted helper functions. Reusable components.
- **3:** Minimal duplication. Some helper functions. Good reusability.
- **2:** Some repeated code. Could benefit from more abstraction.
- **1:** Significant code duplication. Limited reusability.
- **0:** Highly repetitive code. No reusability.

**Rubric Points:** ___/5

### **Section 1 Total: ___/25**

---

## 2. Functionality & Requirements (40 points / 40%)

### 2.1 Data Extraction (6 points)
- **4:** Extracts from CSV AND Azure SQL. Handles both sources seamlessly.
- **3:** Extracts from CSV and Azure SQL. Minor issues with one source.
- **2:** Extracts from CSV and attempts Azure SQL but has issues.
- **1:** Extracts from CSV only. No Azure SQL support.
- **0:** Cannot extract data.

**Rubric Points:** ___/6

### 2.2 Data Transformation (6 points)
- **4:** All transformations work: column normalization, date parsing, type conversion, null handling.
- **3:** Most transformations work. Minor issues with one transformation type.
- **2:** Basic transformations work (e.g., column cleanup) but missing some features.
- **1:** Minimal transformation implemented.
- **0:** No transformation or data unchanged.

**Rubric Points:** ___/6

### 2.3 Data Loading - SQLite (6 points)
- **4:** Data reliably loads to SQLite. Can overwrite/append. Data is queryable. Handles edge cases.
- **3:** Data loads to SQLite. Mostly overwrite strategy. Data is queryable.
- **2:** Data loads to SQLite with some issues. May have data integrity problems.
- **1:** Data partially loads or has significant issues.
- **0:** Cannot load to SQLite.

**Rubric Points:** ___/6

### 2.4 Azure Integration (6 points)
- **4:** Both Azure Blob upload AND Azure SQL read implemented and working.
- **3:** Azure Blob upload OR Azure SQL read working well. Other has minor issues.
- **2:** Azure integration attempted. One feature partially works.
- **1:** Azure integration minimal or mostly broken.
- **0:** No Azure integration.

**Rubric Points:** ___/6

### 2.5 Reporting & Visualization (6 points)
- **4:** Comprehensive HTML report. Multiple visualizations. Professional appearance.
- **3:** Good HTML report with statistics. At least one chart. Clean layout.
- **2:** Basic HTML report generated. Chart or statistics present.
- **1:** Report generated but minimal content or formatting issues.
- **0:** No report generation.

**Rubric Points:** ___/6

### 2.6 Email Integration (4 points)
- **4:** Sends email with HTML body AND attachments. Gmail SMTP configured correctly.
- **3:** Sends email with body and/or attachments. Some SMTP issues resolved.
- **2:** Email sending attempted but has issues (e.g., authentication, attachments).
- **1:** Email function present but doesn't work.
- **0:** No email functionality.

**Rubric Points:** ___/4

### **Section 2 Total: ___/40**

---

## 3. Configuration & Security (10 points / 10%)

### 3.1 Environment Configuration (5 points)
- **4:** Complete .env.example. All variables documented. .gitignore prevents commits.
- **3:** Good .env.example with most variables. Documentation present.
- **2:** .env.example exists but incomplete or poorly documented.
- **1:** Minimal .env configuration.
- **0:** No .env management or hardcoded credentials.

**Rubric Points:** ___/5

### 3.2 Security Practices (5 points)
- **4:** No credentials in code. .env excluded from git. Safe credential handling.
- **3:** No visible credentials. .env properly ignored.
- **2:** Some attempt at credential hiding but issues present.
- **1:** Credentials may be exposed in repository or code.
- **0:** Credentials hardcoded and visible.

**Rubric Points:** ___/5

### **Section 3 Total: ___/10**

---

## 4. Documentation (10 points / 10%)

### 4.1 README & Setup Instructions (5 points)
- **4:** Comprehensive README. Step-by-step setup. Troubleshooting section. Usage examples.
- **3:** Good README with setup steps. Basic troubleshooting. Usage examples.
- **2:** README present. Setup instructions somewhat unclear. Limited examples.
- **1:** Basic README. Vague instructions.
- **0:** No README or unusable instructions.

**Rubric Points:** ___/5

### 4.2 Project Documentation (5 points)
- **4:** CAPSTONE_PROJECT.md with architecture, design, all requirements documented.
- **3:** Good project documentation covering most aspects.
- **2:** Basic documentation present but incomplete.
- **1:** Minimal documentation.
- **0:** No project documentation.

**Rubric Points:** ___/5

### **Section 4 Total: ___/10**

---

## 5. Testing & Reliability (10 points / 10%)

### 5.1 End-to-End Testing (5 points)
- **4:** Pipeline tested with sample data. All components work together. Reproducible runs.
- **3:** Pipeline works with sample data. Minor issues discovered and documented.
- **2:** Pipeline works but has occasional issues. Some debugging needed.
- **1:** Pipeline works partially. Significant issues to resolve.
- **0:** Pipeline doesn't work or untested.

**Rubric Points:** ___/5

### 5.2 Edge Case Handling (5 points)
- **4:** Handles missing files, invalid data, connection failures gracefully.
- **3:** Handles most edge cases. Some scenarios not covered.
- **2:** Basic edge case handling. Some scenarios cause crashes.
- **1:** Minimal edge case handling.
- **0:** No edge case handling. Crashes easily.

**Rubric Points:** ___/5

### **Section 5 Total: ___/10**

---

## SCORING SUMMARY

| Category | Points | Weight | Score |
|----------|--------|--------|-------|
| 1. Code Quality | 25 | 30% | ___/25 |
| 2. Functionality | 40 | 40% | ___/40 |
| 3. Config & Security | 10 | 10% | ___/10 |
| 4. Documentation | 10 | 10% | ___/10 |
| 5. Testing & Reliability | 10 | 10% | ___/10 |
| **TOTAL** | **95** | **100%** | **___/95** |

### Final Letter Grade Conversion
- **90-95 (A):** Excellent work. Well-structured, fully functional, well-documented.
- **80-89 (B):** Good work. Most requirements met. Well-documented with minor issues.
- **70-79 (C):** Satisfactory work. Core requirements met but with notable issues.
- **60-69 (D):** Passing but incomplete. Significant functionality missing.
- **Below 60 (F):** Failing. Major requirements not met or non-functional.

**Final Grade: ___/95 = ____%**

---

## Bonus Points (Optional, +5 max)

- [ ] **Unit Tests (1-2 pts):** pytest-based tests for key functions
- [ ] **CI/CD Integration (1-2 pts):** GitHub Actions or similar for automated testing
- [ ] **Advanced Analytics (1 pt):** Additional data analysis or machine learning model
- [ ] **Web Dashboard (1-2 pts):** Streamlit/Flask interface for reports
- [ ] **Scheduler Implementation (1 pt):** Automated daily/scheduled runs
- [ ] **Enhanced Security (1 pt):** Encryption, audit logging, etc.

**Bonus Points:** ___/5

**FINAL TOTAL: ___/100**

---

## Feedback Comments

### Strengths:
(What the student did well)

---

### Areas for Improvement:
(What could be enhanced)

---

### Specific Feedback:
(Detailed comments on implementations)

---

## Code Review Checklist (Use during grading)

- [ ] Code runs without syntax errors
- [ ] All required modules present and imported correctly
- [ ] .env.example provided with all variables
- [ ] README includes setup instructions
- [ ] Functions have docstrings
- [ ] No hardcoded credentials
- [ ] Error messages are meaningful
- [ ] Database created and queryable
- [ ] Reports generated successfully
- [ ] Email sending tested (if enabled)
- [ ] Azure features work (if implemented)
- [ ] Code follows naming conventions
- [ ] Unnecessary prints removed or logging used
- [ ] File paths use Path() or os.path methods
- [ ] No commented-out code blocks

## Interview Questions (For Defenses/Presentations)

1. Walk me through the data flow in your pipeline.
2. How does your code handle missing or invalid data?
3. Why did you choose SQLite over other databases?
4. What's the purpose of the .env file and why is it important?
5. How would you scale this pipeline to handle 1GB+ datasets?
6. What errors could occur in production and how would you handle them?
7. Explain your transformation logic - why those specific steps?
8. How does your email functionality work? What could go wrong?
9. If you had to add one more feature, what would it be?
10. How would you monitor this pipeline if it ran automatically every day?

---

**Grader Name:** ________________  
**Date:** ________________  
**Student Name:** ________________  
