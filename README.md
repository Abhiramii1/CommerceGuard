# CommerceGuard – E-commerce Quality Engineering Project

## 1. Project Overview

CommerceGuard is a software quality engineering project focused on validating critical e-commerce workflows using automated testing techniques.

The project combines functional testing, browser automation, API validation, SQL-based database testing, and structured test documentation to demonstrate practical QA engineering skills.

## 2. Application Under Test

- **Application:** SauceDemo (Swag Labs)
- **Website:** https://www.saucedemo.com/
- **Testing Focus:** E-commerce workflows and application quality

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Test scripting |
| Playwright | Browser automation |
| Pytest | Test execution and reporting |
| SQLite | Database testing practice |
| SQL | Data validation queries |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

## 4. Testing Coverage

### UI Automation Testing
- Store homepage validation
- Valid login functionality
- Invalid login validation
- Add-to-cart functionality
- Product sorting by price
- Successful checkout workflow

### API Testing
- HTTP response status validation
- Product ID verification
- Product title validation

### Database Testing
- Product record existence
- Product price validation
- Stock quantity validation
- Non-existent product validation

*Note: Database tests use a sample SQLite database created for testing purposes.*

## 5. Project Structure

```text
CommerceGuard/
├── 01_Project_Documentation/
├── 02_Test_Plan/
├── 03_Test_Cases/
├── 04_Bug_Reports/
├── 05_API_Testing/
├── 06_SQL_Testing/
├── 07_Automation/
├── tests/
│   ├── conftest.py
│   ├── test_store_homepage.py
│   ├── test_login.py
│   ├── test_checkout.py
│   ├── test_api.py
│   └── test_database.py
├── .gitignore
└── README.md
```

## 6. Test Execution

Run the complete automated test suite from the project directory:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
```

## 7. Latest Test Execution Results

| Metric | Result |
|---|---:|
| Total tests | 13 |
| Passed | 13 |
| Failed | 0 |
| Execution time | 33.16 seconds |

**Overall result: 13/13 tests passed.**

## 8. Project Objective

To demonstrate practical software quality engineering skills through browser automation, functional testing, API validation, SQL-based data verification, and professional test documentation.

## 9. Project Status

Initial automated test suite implemented and executed successfully. Test execution documentation maintained in the project repository.