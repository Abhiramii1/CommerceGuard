# CommerceGuard – Test Plan

## 1. Introduction

This document defines the testing approach for the CommerceGuard e-commerce quality engineering project.

## 2. Testing Objectives

- Verify core e-commerce functionality.
- Validate login and authentication behaviour.
- Verify shopping cart operations.
- Validate checkout workflows.
- Check API response data.
- Perform SQL-based data validation.

## 3. Scope of Testing

### In Scope
- Homepage testing
- Login testing
- Product sorting
- Add-to-cart functionality
- Checkout workflow
- API response validation
- SQLite database validation

### Out of Scope
- Payment gateway integration
- Security penetration testing
- Performance and load testing
- Cross-browser compatibility testing

## 4. Testing Types

- Functional Testing
- UI Automation Testing
- API Testing
- Database Testing
- Regression Testing

## 5. Testing Tools

- Python
- Playwright
- Pytest
- SQLite
- SQL
- Git and GitHub

## 6. Test Environment

- Operating System: Windows
- Browser: Chromium
- Automation Framework: Playwright
- Test Framework: Pytest
- Database: SQLite

## 7. Entry Criteria

- Application is accessible.
- Test environment is configured.
- Required dependencies are installed.
- Test scripts are available.

## 8. Exit Criteria

- All planned tests have been executed.
- Test results are documented.
- Failures are investigated and recorded.
- Test execution report is updated.

## 9. Risks and Limitations

- External application availability may affect UI tests.
- API availability depends on the external service.
- SQLite tests use a separate sample database.
- Browser or application changes may require test updates.

## 10. Test Execution Result

Latest recorded execution:
- Total Tests: 13
- Passed: 13
- Failed: 0