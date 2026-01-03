from config.database import cursor, db

def get_all_products():
    cursor.execute("SELECT * FROM products")
    return cursor.fetchall()

def get_product_by_id(product_id):
    cursor.execute("SELECT * FROM products WHERE id=%s", (product_id,))
    return cursor.fetchone()

def get_product_by_name(name):
    cursor.execute("SELECT * FROM products WHERE name=%s", (name,))
    return cursor.fetchone()

def search_products(keyword):
    cursor.execute(
        "SELECT * FROM products WHERE name LIKE %s",
        ('%' + keyword + '%',)
    )
    return cursor.fetchall()

def create_product(name, price, stock, description, image):
    cursor.execute("""
        INSERT INTO products (name,price,stock,description,image)
        VALUES (%s,%s,%s,%s,%s)
    """, (name, price, stock, description, image))
    db.commit()

def update_product(product_id, name, price, stock, description, image=None):
    if image:
        cursor.execute("""
            UPDATE products
            SET name=%s, price=%s, stock=%s, description=%s, image=%s
            WHERE id=%s
        """, (name, price, stock, description, image, product_id))
    else:
        cursor.execute("""
            UPDATE products
            SET name=%s, price=%s, stock=%s, description=%s
            WHERE id=%s
        """, (name, price, stock, description, product_id))
    db.commit()

def delete_product(product_id):
    cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
    db.commit()

def reduce_stock(product_id, qty):
    cursor.execute(
        "UPDATE products SET stock = stock - %s WHERE id=%s",
        (qty, product_id)
    )
    db.commit()

def update_stock(product_id, qty, action):
    if action == 'tambah':
        cursor.execute(
            "UPDATE products SET stock = stock + %s WHERE id=%s",
            (qty, product_id)
        )
    else:
        cursor.execute(
            "UPDATE products SET stock = GREATEST(stock - %s,0) WHERE id=%s",
            (qty, product_id)
        )
    db.commit()
