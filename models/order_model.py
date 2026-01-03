from config.database import cursor, db

def create_order(
    user_id, product_name, quantity, product_price,
    payment_method, address,
    customer_name, customer_email, customer_phone
):
    total_price = quantity * product_price
    cursor.execute("""
        INSERT INTO orders
        (user_id, product_name, quantity, product_price, total_price,
         payment_method, address, customer_name, customer_email,
         customer_phone, status)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,'pending')
    """, (
        user_id, product_name, quantity, product_price, total_price,
        payment_method, address, customer_name, customer_email, customer_phone
    ))
    db.commit()
    return total_price

def get_orders_by_user(user_id):
    cursor.execute(
        "SELECT * FROM orders WHERE user_id=%s ORDER BY created_at DESC",
        (user_id,)
    )
    return cursor.fetchall()

def get_all_orders():
    cursor.execute("""
        SELECT orders.id, users.name AS user_name,
               orders.product_name, orders.quantity,
               orders.total_price, orders.status, orders.created_at
        FROM orders
        JOIN users ON orders.user_id = users.id
    """)
    return cursor.fetchall()

def update_order_status(order_id, status):
    cursor.execute(
        "UPDATE orders SET status=%s WHERE id=%s",
        (status, order_id)
    )
    db.commit()

def get_order_detail(order_id, user_id):
    cursor.execute(
        "SELECT * FROM orders WHERE id=%s AND user_id=%s",
        (order_id, user_id)
    )
    return cursor.fetchone()

def delete_order(order_id, user_id):
    cursor.execute(
        "DELETE FROM orders WHERE id=%s AND user_id=%s",
        (order_id, user_id)
    )
    db.commit()
