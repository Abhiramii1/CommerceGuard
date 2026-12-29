# CommerceGuard – E-commerce Quality Engineering Project

## 1. Project Overview

CommerceGuard is an e-commerce quality assurance project designed to validate essential online shopping workflows through automated testing.

It focuses on functional testing, UI automation, API validation and database testing.

## 2. Application Under Test

- Application: SauceDemo (Swag Labs)
- Website: https://www.saucedemo.com/

## 3. Technologies Used

- Python
- Playwright
- Pytest
- SQLite
- SQL
- Visual Studio Code

## 4. Testing Coverage

### UI Automation Testing
- Homepage validation
- Valid login
- Invalid login
- Add product to cart
- Checkout workflow

### API Testing
- HTTP status code validation
- Product ID validation
- Product title validation

### Database Testing
- Product record validation
- Product price validation
- Stock quantity validation
- Non-existent product validation

## 5. Project Structure

- 01_Project_Documentation
- 02_Test_Plan
- 03_Test_Cases
- 04_Bug_Reports
- 05_API_Testing
- 06_SQL_Testing
- 07_Automation
- tests

## 6. How to Execute Tests

Run the following command from the project directory:

```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
```

## 7. Project Objective

To demonstrate practical quality engineering skills through automated UI testing, API validation, database testing and structured test documentation.

## 8. Project Status

Initial automated test suite implemented and successfully executed.