import sqlite3
import pytest


@pytest.fixture
def database():
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    """)

    connection.execute("""
        INSERT INTO products (id, name, price, stock)
        VALUES
        (1, 'Laptop', 55000, 10),
        (2, 'Mouse', 800, 25),
        (3, 'Keyboard', 1500, 15)
    """)

    yield connection
    connection.close()


def test_product_exists(database):
    result = database.execute(
        "SELECT * FROM products WHERE id = 1"
    ).fetchone()

    assert result is not None


def test_product_price(database):
    result = database.execute(
        "SELECT price FROM products WHERE id = 1"
    ).fetchone()

    assert result[0] == 55000


def test_product_stock(database):
    result = database.execute(
        "SELECT stock FROM products WHERE id = 2"
    ).fetchone()

    assert result[0] == 25


def test_nonexistent_product(database):
    result = database.execute(
        "SELECT * FROM products WHERE id = 999"
    ).fetchone()

    assert result is None