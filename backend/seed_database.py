import sqlite3

from database import get_connection


def seed_database():

    connection = get_connection()
    cursor = connection.cursor()

    # -------------------------
    # CUSTOMERS
    # -------------------------

    customers = [
        ("Rahul Sharma", "rahul@example.com", "9876543210"),
        ("Priya Reddy", "priya@example.com", "9876543211"),
        ("Arjun Kumar", "arjun@example.com", "9876543212"),
        ("Sneha Rao", "sneha@example.com", "9876543213"),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO customers
        (name, email, phone)
        VALUES (?, ?, ?)
    """, customers)


    # -------------------------
    # PRODUCTS
    # -------------------------

    products = [
        ("Wireless Headphones", 2999.00, "Electronics"),
        ("Smart Watch", 4999.00, "Electronics"),
        ("Laptop Backpack", 1499.00, "Accessories"),
        ("Mechanical Keyboard", 3499.00, "Computer Accessories"),
        ("USB-C Charger", 1299.00, "Electronics"),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO products
        (name, price, category)
        VALUES (?, ?, ?)
    """, products)


    # -------------------------
    # ORDERS
    # -------------------------

    orders = [
        (
            "NS1001",
            1,
            1,
            1,
            "Shipped",
            "TRK100001",
            "2026-08-28"
        ),
        (
            "NS1002",
            2,
            2,
            1,
            "Processing",
            None,
            "2026-09-01"
        ),
        (
            "NS1003",
            3,
            3,
            2,
            "Delivered",
            "TRK100003",
            "2026-08-25"
        ),
        (
            "NS1004",
            4,
            4,
            1,
            "Cancelled",
            None,
            "2026-08-20"
        ),
        (
            "NS1005",
            1,
            5,
            1,
            "Delivered",
            "TRK100005",
            "2026-08-30"
        ),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        (
            order_number,
            customer_id,
            product_id,
            quantity,
            status,
            tracking_number,
            order_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, orders)


    # -------------------------
    # REFUNDS
    # -------------------------

    refunds = [
        (
            3,
            "Requested",
            "Product arrived damaged",
            "2026-09-01"
        ),
        (
            4,
            "Completed",
            "Customer requested cancellation",
            "2026-08-21"
        ),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO refunds
        (
            order_id,
            status,
            reason,
            requested_date
        )
        VALUES (?, ?, ?, ?)
    """, refunds)


    connection.commit()
    connection.close()

    print("NovaShop test data inserted successfully.")


if __name__ == "__main__":
    seed_database()