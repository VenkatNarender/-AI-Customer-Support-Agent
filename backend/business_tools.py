from backend.database import get_connection


def get_order_status(order_number: str):
    """
    Retrieve order information from the NovaShop database.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            orders.order_number,
            customers.name AS customer_name,
            products.name AS product_name,
            orders.quantity,
            orders.status,
            orders.tracking_number,
            orders.order_date
        FROM orders

        JOIN customers
            ON orders.customer_id = customers.id

        JOIN products
            ON orders.product_id = products.id

        WHERE orders.order_number = ?
    """, (order_number,))

    order = cursor.fetchone()

    connection.close()

    if order is None:
        return None

    return {
        "order_number": order["order_number"],
        "customer_name": order["customer_name"],
        "product_name": order["product_name"],
        "quantity": order["quantity"],
        "status": order["status"],
        "tracking_number": order["tracking_number"],
        "order_date": order["order_date"]
    }

def check_refund_status(order_number: str):
    """
    Retrieve refund information for a NovaShop order.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            orders.order_number,
            customers.name AS customer_name,
            refunds.status AS refund_status,
            refunds.reason,
            refunds.requested_date
        FROM refunds

        JOIN orders
            ON refunds.order_id = orders.id

        JOIN customers
            ON orders.customer_id = customers.id

        WHERE orders.order_number = ?
    """, (order_number,))

    refund = cursor.fetchone()

    connection.close()

    if refund is None:
        return None

    return {
        "order_number": refund["order_number"],
        "customer_name": refund["customer_name"],
        "refund_status": refund["refund_status"],
        "reason": refund["reason"],
        "requested_date": refund["requested_date"]
    }


def get_product_details(product_name: str):
    """
    Retrieve product information from the NovaShop database.
    """

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            name,
            price,
            category
        FROM products
        WHERE LOWER(name) = LOWER(?)
    """, (product_name,))

    product = cursor.fetchone()

    connection.close()

    if product is None:
        return None

    return {
        "product_name": product["name"],
        "price": product["price"],
        "category": product["category"]
    }

if __name__ == "__main__":

    print("\n========== ORDER TEST ==========\n")

    order = get_order_status("NS1001")

    if order:
        for key, value in order.items():
            print(f"{key}: {value}")
    else:
        print("Order not found.")


    print("\n========== REFUND TEST ==========\n")

    refund = check_refund_status("NS1003")

    if refund:
        for key, value in refund.items():
            print(f"{key}: {value}")
    else:
        print("Refund not found.")


    print("\n=================================\n")
