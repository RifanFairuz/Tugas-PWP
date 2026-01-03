from config.database import cursor, db

def get_user_by_email(email):
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    return cursor.fetchone()

def get_user_by_username_admin(username):
    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND role='admin'",
        (username,)
    )
    return cursor.fetchone()

def get_user_by_id(user_id):
    cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
    return cursor.fetchone()

def create_user(name, email, password):
    cursor.execute(
        "INSERT INTO users (name,email,password) VALUES (%s,%s,%s)",
        (name, email, password)
    )
    db.commit()

def create_admin(name, username, password):
    cursor.execute("""
        INSERT INTO users (name, username, password, role)
        VALUES (%s,%s,%s,'admin')
    """, (name, username, password))
    db.commit()

def update_profile(user_id, phone, address):
    cursor.execute(
        "UPDATE users SET phone=%s, address=%s WHERE id=%s",
        (phone, address, user_id)
    )
    db.commit()

def get_all_users():
    cursor.execute("SELECT id,name,email,phone,address,role FROM users")
    return cursor.fetchall()
