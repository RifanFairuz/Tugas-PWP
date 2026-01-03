from config.database import cursor, db

def get_cart(user_id):
    cursor.execute("""
        SELECT p.*, c.quantity
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id=%s
    """, (user_id,))
    return cursor.fetchall()

def add_to_cart(user_id, product_id, quantity):
    cursor.execute("""
        INSERT INTO cart (user_id, product_id, quantity)
        VALUES (%s,%s,%s)
        ON DUPLICATE KEY UPDATE quantity = quantity + %s
    """, (user_id, product_id, quantity, quantity))
    db.commit()

def update_cart_quantity(user_id, product_id, quantity):
    cursor.execute(
        "UPDATE cart SET quantity=%s WHERE user_id=%s AND product_id=%s",
        (quantity, user_id, product_id)
    )
    db.commit()

def remove_from_cart(user_id, product_id):
    cursor.execute(
        "DELETE FROM cart WHERE user_id=%s AND product_id=%s",
        (user_id, product_id)
    )
    db.commit()

def clear_cart(user_id):
    cursor.execute(
        "DELETE FROM cart WHERE user_id=%s",
        (user_id,)
    )
    db.commit()
