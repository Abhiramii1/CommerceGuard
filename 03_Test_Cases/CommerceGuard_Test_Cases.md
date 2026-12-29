# CommerceGuard – Test Cases

## 1. Login Testing

| Test ID | Test Scenario | Test Data | Expected Result |
|---|---|---|---|
| TC_LOGIN_01 | Valid login | standard_user / secret_sauce | User navigates to inventory page |
| TC_LOGIN_02 | Invalid password | standard_user / wrong_password | Error message is displayed |

## 2. Product Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC_PRODUCT_01 | Add product to cart | Cart badge displays 1 |
| TC_PRODUCT_02 | Sort products by price, low to high | Product prices appear in ascending order |

## 3. Checkout Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC_CHECKOUT_01 | Complete checkout with valid details | Order confirmation is displayed |

## 4. API Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC_API_01 | Verify API response status | HTTP status is 200 |
| TC_API_02 | Verify product ID | Product ID equals 1 |
| TC_API_03 | Verify product title | Product title is a non-empty string |

## 5. Database Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC_DB_01 | Verify product record exists | Matching record is returned |
| TC_DB_02 | Verify product price | Price equals expected value |
| TC_DB_03 | Verify product stock | Stock equals expected quantity |
| TC_DB_04 | Search for non-existent product | No record is returned |

## 6. Test Summary

- Total documented test cases: 12
- Test categories: Login, Product, Checkout, API, Database
- Automation framework: Pytest and Playwright, with SQLite for database tests