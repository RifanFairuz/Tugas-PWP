from config.database import cursor, db

def get_wishlist(user_id):
    cursor.execute("""
        SELECT p.*
        FROM wishlist w
        JOIN products p ON w.product_id = p.id
        WHERE w.user_id=%s
    """, (user_id,))
    return cursor.fetchall()

def add_to_wishlist(user_id, product_id):
    cursor.execute(
        "INSERT IGNORE INTO wishlist (user_id, product_id) VALUES (%s,%s)",
        (user_id, product_id)
    )
    db.commit()

def remove_from_wishlist(user_id, product_id):
    cursor.execute(
        "DELETE FROM wishlist WHERE user_id=%s AND product_id=%s",
        (user_id, product_id)
    )
    db.commit()
