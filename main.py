# # opsional jika ingin mengunakan app dalam satu Folder 
# from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
# from werkzeug.security import generate_password_hash, check_password_hash
# from werkzeug.utils import secure_filename
# from functools import wraps
# import mysql.connector, os, datetime

# app = Flask(__name__)
# app.secret_key = "secretkey123"
# UPLOAD_FOLDER = 'static/image/'
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# if not os.path.exists(UPLOAD_FOLDER):
#     os.makedirs(UPLOAD_FOLDER)

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="",
#     database="fairuzfood"
# )
# cursor = db.cursor(dictionary=True)

# def login_required(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         if 'user_id' not in session:
#             flash("Silakan login dulu", "warning")
#             return redirect(url_for('login'))
#         return func(*args, **kwargs)
#     return wrapper

# def admin_required(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         if 'admin' not in session:
#             flash("Silakan login sebagai admin", "warning")
#             return redirect(url_for('admin_login'))
#         return func(*args, **kwargs)
#     return wrapper

# @app.route('/')
# def home():
#     cursor.execute("SELECT * FROM products")
#     products = cursor.fetchall()
#     return render_template('index.html', menu_items=products)

# @app.route('/products')
# def products():
#     cursor.execute("SELECT * FROM products")
#     menu_items = cursor.fetchall()
#     return render_template('products.html', menu_items=menu_items)

# @app.route('/register', methods=['GET','POST'])
# def register():
#     if request.method == 'POST':
#         name = request.form['name']
#         email = request.form['email']
#         password = generate_password_hash(request.form['password'])
#         cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
#         if cursor.fetchone():
#             flash("Email sudah terdaftar", "danger")
#         else:
#             cursor.execute("INSERT INTO users (name,email,password) VALUES (%s,%s,%s)", (name,email,password))
#             db.commit()
#             flash("Registrasi berhasil! Silakan login", "success")
#             return redirect(url_for('login'))
#     return render_template('register.html')

# @app.route('/login', methods=['GET','POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']
#         cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
#         user = cursor.fetchone()
#         if user and check_password_hash(user['password'], password):
#             session['user_id'] = user['id']
#             flash("Login berhasil", "success")
#             return redirect(url_for('home'))
#         flash("Login gagal", "danger")
#     return render_template('login.html')

# @app.route('/logout')
# def logout():
#     session.clear()
#     flash("Logout berhasil", "success")
#     return redirect(url_for('login'))

# @app.route('/profile')
# @login_required
# def profile():
#     cursor.execute("SELECT * FROM users WHERE id=%s", (session['user_id'],))
#     user = cursor.fetchone()
#     cursor.execute("SELECT * FROM orders WHERE user_id=%s ORDER BY created_at DESC", (session['user_id'],))
#     orders = cursor.fetchall()
#     return render_template("profile.html", user=user, orders=orders)

# @app.route('/profile/update', methods=['GET','POST'])
# @login_required
# def update_profile():
#     cursor.execute("SELECT * FROM users WHERE id=%s", (session['user_id'],))
#     user = cursor.fetchone()
#     if request.method == 'POST':
#         phone = request.form.get('phone')
#         address = request.form.get('address')
#         cursor.execute("UPDATE users SET phone=%s, address=%s WHERE id=%s", (phone,address,session['user_id']))
#         db.commit()
#         flash("Profile berhasil diperbarui", "success")
#         return redirect(url_for('profile'))
#     return render_template('update_profile.html', user=user)

# @app.route('/order', methods=['GET','POST'])
# @login_required
# def order():
#     cursor.execute("SELECT * FROM products")
#     menu_items = cursor.fetchall()
#     if request.method == 'POST':
#         customer_name = request.form.get('customer_name')
#         customer_email = request.form.get('customer_email')
#         customer_phone = request.form.get('customer_phone')
#         customer_address = request.form.get('customer_address')
#         payment_method = request.form.get('payment_method')
#         product_names = request.form.getlist('product_name[]')
#         quantities = request.form.getlist('quantity[]')
#         total_order_price = 0
#         cursor.execute("UPDATE users SET phone=%s, address=%s WHERE id=%s", (customer_phone, customer_address, session['user_id']))
#         db.commit()
#         for product_name, qty in zip(product_names, quantities):
#             if not product_name or int(qty) <= 0:
#                 continue
#             quantity = int(qty)
#             cursor.execute("SELECT id, price, stock FROM products WHERE name=%s", (product_name,))
#             product = cursor.fetchone()
#             if not product:
#                 continue
#             if product['stock'] < quantity:
#                 flash(f"Stok {product_name} tidak mencukupi", "danger")
#                 return redirect(url_for('order'))
#             total_price = product['price'] * quantity
#             total_order_price += total_price
#             cursor.execute("""INSERT INTO orders
#                               (user_id, product_name, quantity, product_price, total_price,
#                                payment_method, address, customer_name, customer_email,
#                                customer_phone, status)
#                               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
#                            (session['user_id'], product_name, quantity, product['price'], total_price,
#                             payment_method, customer_address, customer_name, customer_email,
#                             customer_phone, 'pending'))
#             cursor.execute("UPDATE products SET stock = stock - %s WHERE id = %s", (quantity, product['id']))
#         db.commit()
#         flash(f"Pesanan berhasil dibuat! Total: Rp {total_order_price:,}", "success")
#         return redirect(url_for('profile'))
#     return render_template('order.html', menu_items=menu_items)

# @app.route('/checkout', methods=['POST'])
# @login_required
# def checkout():
#     cursor.execute("SELECT * FROM cart WHERE user_id=%s", (session['user_id'],))
#     cart_items = cursor.fetchall()

#     total_order_price = 0
#     for item in cart_items:
#         cursor.execute("SELECT stock, name, price FROM products WHERE id=%s", (item['product_id'],))
#         product = cursor.fetchone()
#         if not product or product['stock'] < item['quantity']:
#             flash(f"Stok {product['name']} tidak cukup!", "danger")
#             return redirect(url_for('cart'))
#         total_order_price += product['price'] * item['quantity']

#     for item in cart_items:
#         cursor.execute("SELECT * FROM products WHERE id=%s", (item['product_id'],))
#         product = cursor.fetchone()
#         cursor.execute("""INSERT INTO orders
#                           (user_id, product_name, quantity, product_price, total_price, status)
#                           VALUES (%s,%s,%s,%s,%s,%s)""",
#                        (session['user_id'], product['name'], item['quantity'], product['price'],
#                         product['price']*item['quantity'], 'pending'))
#         cursor.execute("UPDATE products SET stock = stock - %s WHERE id=%s", (item['quantity'], product['id']))

#     cursor.execute("DELETE FROM cart WHERE user_id=%s", (session['user_id'],))
#     db.commit()

#     flash(f"Checkout berhasil! Total: Rp {total_order_price:,}", "success")
#     return redirect(url_for('profile'))

# @app.route('/cart')
# @login_required
# def cart():
#     cursor.execute("""SELECT p.*, c.quantity
#                       FROM cart c JOIN products p ON c.product_id=p.id
#                       WHERE c.user_id=%s""", (session['user_id'],))
#     cart_data = cursor.fetchall()
#     return render_template('cart.html', cart=cart_data)

# @app.route('/add_cart/<int:product_id>')
# @login_required
# def add_cart(product_id):
#     cursor.execute("SELECT * FROM cart WHERE user_id=%s AND product_id=%s", (session['user_id'], product_id))
#     if cursor.fetchone():
#         cursor.execute("""
#             UPDATE cart 
#             SET quantity = quantity + 1 
#             WHERE user_id=%s AND product_id=%s
#         """, (session['user_id'], product_id))
#         flash("Produk sudah ada di cart", "warning")
#     else:
#         cursor.execute("INSERT INTO cart (user_id,product_id,quantity) VALUES (%s,%s,1)", (session['user_id'], product_id))
#         db.commit()
#         flash("Produk ditambahkan ke cart", "success")
#     return redirect(url_for('cart'))

# @app.route('/remove_cart/<int:product_id>')
# @login_required
# def remove_cart(product_id):
#     cursor.execute("DELETE FROM cart WHERE user_id=%s AND product_id=%s", (session['user_id'], product_id))
#     db.commit()
#     flash("Produk dihapus dari cart", "success")
#     return redirect(url_for('cart'))

# @app.route('/wishlist')
# @login_required
# def wishlist():
#     cursor.execute("""SELECT p.* FROM wishlist w
#                       JOIN products p ON w.product_id=p.id
#                       WHERE w.user_id=%s""",(session['user_id'],))
#     wishlist_data = cursor.fetchall()
#     return render_template('wishlist.html', wishlist=wishlist_data)

# @app.route('/add_wishlist/<int:product_id>')
# @login_required
# def add_wishlist(product_id):
#     cursor.execute("INSERT IGNORE INTO wishlist (user_id,product_id) VALUES (%s,%s)", (session['user_id'], product_id))
#     db.commit()
#     if cursor.rowcount == 0:
#         flash("Produk sudah ada di wishlist", "info")
#     else:
#         flash("Produk ditambahkan ke wishlist", "success")
#     return redirect(url_for('wishlist'))

# @app.route('/remove_wishlist/<int:product_id>')
# @login_required
# def remove_wishlist(product_id):
#     cursor.execute("DELETE FROM wishlist WHERE user_id=%s AND product_id=%s", (session['user_id'], product_id))
#     db.commit()
#     flash("Produk dihapus dari wishlist", "success")
#     return redirect(url_for('wishlist'))

# @app.route('/search')
# def search():
#     q = request.args.get('q','')
#     cursor.execute("SELECT * FROM products WHERE name LIKE %s", ('%' + q + '%',))
#     results = cursor.fetchall()
#     return render_template('search.html', results=results, keyword=q)

# @app.route('/admin/create', methods=['GET', 'POST'])
# def create_admin():
#     if request.method == 'POST':
#         name = request.form['name']
#         username = request.form['username']
#         password = generate_password_hash(request.form['password'])

#         cursor.execute("""
#             INSERT INTO users (name, username, password, role)
#             VALUES (%s,%s,%s,'admin')
#         """, (name, username, password))
#         db.commit()

#         flash("Admin berhasil dibuat", "success")
#         return redirect(url_for('admin_login'))

#     return render_template('admin/create_admin.html')

# @app.route('/admin/login', methods=['GET','POST'])
# def admin_login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         cursor.execute("SELECT * FROM users WHERE username=%s AND role='admin'", (username,))
#         admin = cursor.fetchone()
#         if admin and check_password_hash(admin['password'], password):
#             session['admin'] = admin['id']
#             flash("Login admin berhasil", "success")
#             return redirect(url_for('admin_dashboard'))
#         flash("Username atau password salah", "danger")
#     return render_template('admin/login.html')

# @app.route('/admin/logout')
# def admin_logout():
#     session.pop('admin', None)
#     flash("Logout admin berhasil", "success")
#     return redirect(url_for('admin_login'))

# @app.route('/admin/dashboard')
# @admin_required
# def admin_dashboard():
#     cursor.execute("SELECT COUNT(*) AS total_produk FROM products")
#     total_produk = cursor.fetchone()['total_produk']
#     cursor.execute("SELECT COUNT(*) AS total_order FROM orders")
#     total_order = cursor.fetchone()['total_order']

#     cursor.execute("""
#         SELECT IFNULL(SUM(total_price), 0) AS total_pendapatan
#         FROM orders
#         WHERE DATE(created_at) = CURDATE()
#     """)
#     total_pendapatan = cursor.fetchone()['total_pendapatan']

#     cursor.execute("""
#         SELECT DATE(created_at) AS tanggal, SUM(total_price) AS total
#         FROM orders
#         GROUP BY DATE(created_at)
#         ORDER BY tanggal ASC
#     """)
#     sales = cursor.fetchall()

#     labels = [str(row['tanggal']) for row in sales]
#     data = [int(row['total']) for row in sales]

#     return render_template(
#         'admin/dashboard.html',
#         total_produk=total_produk,
#         total_order=total_order,
#         total_pendapatan=total_pendapatan,
#         labels=labels,
#         data=data
#     )

# @app.route('/admin/products')
# @admin_required
# def admin_products():
#     cursor.execute("SELECT * FROM products")
#     products = cursor.fetchall()
#     return render_template('admin/products.html', products=products)

# @app.route('/admin/products/add', methods=['POST'])
# @admin_required
# def add_product():
#     name = request.form['name']
#     price = request.form['price']
#     stock = request.form['stock']
#     description = request.form.get('description', '')
#     image_file = request.files.get('image')
#     filename = ''
#     if image_file and image_file.filename != '':
#         filename = secure_filename(image_file.filename)
#         image_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
#     cursor.execute("INSERT INTO products (name, price, stock, description, image) VALUES (%s,%s,%s,%s,%s)",
#                    (name, price, stock, description, filename))
#     db.commit()
#     flash("Produk berhasil ditambahkan", "success")
#     return redirect(url_for('admin_products'))

# @app.route('/admin/products/edit/<int:id>', methods=['GET','POST'])
# @admin_required
# def edit_product(id):
#     cursor.execute("SELECT * FROM products WHERE id=%s", (id,))
#     product = cursor.fetchone()
#     if request.method == 'POST':
#         name = request.form['name']
#         price = request.form['price']
#         stock = request.form['stock']
#         description = request.form.get('description','')
#         image_file = request.files.get('image')
#         if image_file and image_file.filename != '':
#             filename = secure_filename(image_file.filename)
#             image_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
#             cursor.execute("UPDATE products SET name=%s, price=%s, stock=%s, description=%s, image=%s WHERE id=%s",
#                            (name, price, stock, description, filename, id))
#         else:
#             cursor.execute("UPDATE products SET name=%s, price=%s, stock=%s, description=%s WHERE id=%s",
#                            (name, price, stock, description, id))
#         db.commit()
#         flash("Produk berhasil diperbarui", "success")
#         return redirect(url_for('admin_products'))
#     return render_template('admin/edit_product.html', product=product)

# @app.route('/admin/products/delete/<int:id>')
# @admin_required
# def delete_product(id):
#     cursor.execute("DELETE FROM products WHERE id=%s", (id,))
#     db.commit()
#     flash("Produk berhasil dihapus", "success")
#     return redirect(url_for('admin_products'))

# @app.route('/admin/stok')
# @admin_required
# def admin_stock():
#     cursor.execute("SELECT * FROM products")
#     products = cursor.fetchall()
#     return render_template('admin/stock.html', products=products)

# @app.route('/admin/stok/update/<int:id>', methods=['POST'])
# @admin_required
# def update_stock(id):
#     jumlah = int(request.form.get('jumlah', 0))
#     aksi = request.form.get('aksi', 'tambah')  

#     if aksi == 'tambah':
#         cursor.execute("UPDATE products SET stock = stock + %s WHERE id = %s", (jumlah, id))
#     else:
#         cursor.execute("UPDATE products SET stock = GREATEST(stock - %s, 0) WHERE id = %s", (jumlah, id))

#     db.commit()
#     flash("Stok berhasil diperbarui", "success")
#     return redirect(url_for('admin_stock'))

# @app.route('/admin/orders')
# @admin_required
# def admin_orders():
#     cursor.execute("""SELECT orders.id, users.name AS user_name,
#                              orders.total_price, orders.status
#                       FROM orders
#                       JOIN users ON orders.user_id = users.id""")
#     orders = cursor.fetchall()
#     return render_template('admin/orders.html', orders=orders)

# @app.route('/admin/orders/update/<int:id>', methods=['POST'])
# @admin_required
# def update_order(id):
#     status = request.form['status']
#     cursor.execute("UPDATE orders SET status=%s WHERE id=%s", (status, id))
#     db.commit()
#     flash("Status order Berhasil di Update", "success")
#     return redirect(url_for('admin_orders'))

# def api_login_required(func):
#     @wraps(func)
#     def decorated(*args, **kwargs):
#         if 'user_id' not in session:
#             return jsonify({
#                 "error": "Unauthorized",
#                 "message": "Silakan login dulu"
#             }), 401
#         return func(*args, **kwargs)
#     return decorated

# @app.route('/api/login', methods=['POST'])
# def api_login():
#     data = request.json
#     email = data.get('email')
#     password = data.get('password')
    
#     cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
#     user = cursor.fetchone()
    
#     if user and check_password_hash(user['password'], password):
#         session['user_id'] = user['id']
#         return jsonify({"status":"success","message":"Login berhasil","user_id":user['id']})
    
#     return jsonify({"status":"error","message":"Email atau password salah"}), 401

# @app.route('/api/register', methods=['POST'])
# def api_register():
#     data = request.json
#     name = data.get('name')
#     email = data.get('email')
#     password = data.get('password')
    
#     if not all([name, email, password]):
#         return jsonify({"status":"error", "message":"Semua field harus diisi"}), 400
    
#     cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
#     if cursor.fetchone():
#         return jsonify({"status":"error", "message":"Email sudah terdaftar"}), 400
    
#     hashed = generate_password_hash(password)
#     cursor.execute("INSERT INTO users (name,email,password) VALUES (%s,%s,%s)", (name,email,hashed))
#     db.commit()
    
#     return jsonify({"status":"success", "message":"Registrasi berhasil"}), 201

# @app.route('/api/profile', methods=['GET'])
# @login_required
# def api_get_profile():
#     cursor.execute("SELECT id, name, email, phone, address FROM users WHERE id=%s", (session['user_id'],))
#     user = cursor.fetchone()
#     if user:
#         return jsonify(user)
#     return jsonify({"error":"User tidak ditemukan"}), 404


# @app.route('/api/profile/update', methods=['PUT'])
# @login_required
# def api_update_profile():
#     data = request.json
#     phone = data.get('phone', '')
#     address = data.get('address', '')

#     cursor.execute("UPDATE users SET phone=%s, address=%s WHERE id=%s", (phone, address, session['user_id']))
#     db.commit()
#     return jsonify({"message":" Berhasil di Update"})

# @app.route('/api/products', methods=['GET'])
# def api_products():
#     cursor.execute("SELECT * FROM products")
#     products = cursor.fetchall()
#     return jsonify(products)

# @app.route('/api/products/<int:id>', methods=['GET'])
# def api_product_detail(id):
#     cursor.execute("SELECT * FROM products WHERE id=%s", (id,))
#     product = cursor.fetchone()
#     if not product:
#         return jsonify({"status":"error","message":"Produk tidak ditemukan"}), 404
#     return jsonify(product)

# @app.route('/api/products/<int:id>', methods=['PUT'])
# @admin_required
# def api_update_product(id):
#     data = request.json
#     name = data.get('name')
#     price = data.get('price')
#     stock = data.get('stock')
#     description = data.get('description', '')

#     cursor.execute("UPDATE products SET name=%s, price=%s, stock=%s, description=%s WHERE id=%s",
#                    (name, price, stock, description, id))
#     db.commit()
#     return jsonify({"message":"Berhasil di Update"})

# @app.route('/api/admin/users', methods=['GET'])
# @admin_required
# def api_admin_users():
#     cursor.execute("SELECT id, name, email, phone, address, role FROM users")
#     users = cursor.fetchall()
#     return jsonify(users)

# @app.route('/api/admin/login', methods=['POST'])
# def api_admin_login():
#     data = request.json
#     username = data.get('username')
#     password = data.get('password')

#     cursor.execute("SELECT * FROM users WHERE username=%s AND role='admin'", (username,))
#     admin = cursor.fetchone()

#     if admin and check_password_hash(admin['password'], password):
#         return jsonify({
#             "status": "success",
#             "admin_id": admin['id'],
#             "message": "Login berhasil"
#         })

#     return jsonify({
#         "status": "error",
#         "message": "Username atau password salah"
#     }), 401

# @app.route('/api/admin/orders', methods=['GET'])
# @admin_required
# def api_admin_orders():
#     cursor.execute("""SELECT orders.id, users.name AS user_name, orders.product_name, orders.quantity,
#                              orders.total_price, orders.status, orders.created_at
#                       FROM orders
#                       JOIN users ON orders.user_id = users.id""")
#     orders = cursor.fetchall()
#     return jsonify(orders)

# @app.route('/api/orders', methods=['GET','POST'])
# @api_login_required
# def api_orders():
#     if request.method == 'GET':
#         cursor.execute("SELECT * FROM orders WHERE user_id=%s", (session['user_id'],))
#         return jsonify(cursor.fetchall())
#     data = request.json
#     cursor.execute("""INSERT INTO orders
#                       (user_id, product_name, quantity, product_price, total_price,
#                        payment_method, address, customer_name, customer_email, customer_phone, status)
#                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
#                    (session['user_id'], data['product_name'], data['quantity'], data['product_price'],
#                     data['quantity']*data['product_price'], data['payment_method'], data['address'],
#                     data['customer_name'], data['customer_email'], data['customer_phone'], 'pending'))
#     db.commit()
#     return jsonify({"message":"Berhasil di buat"}), 201

# @app.route('/api/orders/<int:order_id>', methods=['GET','PUT','DELETE'])
# @api_login_required
# def api_order_detail(order_id):
#     if request.method == 'GET':
#         cursor.execute("SELECT * FROM orders WHERE id=%s AND user_id=%s", (order_id, session['user_id']))
#         order = cursor.fetchone()
#         if order:
#             return jsonify(order)
#         return jsonify({"error":"Order tidak ditemukan"}), 404
    
#     if request.method == 'PUT':
#         data = request.json
#         cursor.execute("UPDATE orders SET status=%s WHERE id=%s AND user_id=%s",
#                        (data.get('status','pending'), order_id, session['user_id']))
#         db.commit()
#         return jsonify({"message":"Berhasil di Update"})
    
#     if request.method == 'DELETE':
#         cursor.execute("DELETE FROM orders WHERE id=%s AND user_id=%s", (order_id, session['user_id']))
#         db.commit()
#         return jsonify({"message":"Berhasil di hapus"})

# @app.route('/api/products/search', methods=['GET'])
# def api_search_products():
#     q = request.args.get('q','')
#     cursor.execute("SELECT * FROM products WHERE name LIKE %s", ('%' + q + '%',))
#     results = cursor.fetchall()
#     return jsonify(results)

# @app.route('/api/cart', methods=['GET','POST'])
# @api_login_required
# def api_cart():
#     if request.method == 'GET':
#         cursor.execute("""SELECT p.*, c.quantity
#                           FROM cart c JOIN products p ON c.product_id=p.id
#                           WHERE c.user_id=%s""", (session['user_id'],))
#         return jsonify(cursor.fetchall())
#     data = request.json
#     cursor.execute("""INSERT INTO cart (user_id, product_id, quantity)
#                       VALUES (%s,%s,%s)
#                       ON DUPLICATE KEY UPDATE quantity = quantity + %s""",
#                    (session['user_id'], data['product_id'], data['quantity'], data['quantity']))
#     db.commit()
#     return jsonify({"message":"Berhasil di tambahkan"})

# @app.route('/api/cart/<int:product_id>', methods=['PUT','DELETE'])
# @api_login_required
# def api_cart_detail(product_id):
#     if request.method == 'PUT':
#         data = request.json
#         cursor.execute("UPDATE cart SET quantity=%s WHERE user_id=%s AND product_id=%s",
#                        (data['quantity'], session['user_id'], product_id))
#         db.commit()
#         return jsonify({"message":"Quantity cart berhasil diperbarui"})
#     if request.method == 'DELETE':
#         cursor.execute("DELETE FROM cart WHERE user_id=%s AND product_id=%s", (session['user_id'], product_id))
#         db.commit()
#         return jsonify({"message":"Berhasil di hapus"})

# # wishlist APi
# @app.route('/api/wishlist', methods=['GET','POST'])
# @api_login_required
# def api_wishlist():
#     if request.method == 'GET':
#         cursor.execute("""SELECT p.* FROM wishlist w
#                           JOIN products p ON w.product_id=p.id
#                           WHERE w.user_id=%s""",(session['user_id'],))
#         return jsonify(cursor.fetchall())
#     data = request.json
#     cursor.execute("INSERT IGNORE INTO wishlist (user_id, product_id) VALUES (%s,%s)", (session['user_id'], data['product_id']))
#     db.commit()
#     return jsonify({"message":"Berhasil di tambahkan"})

# @app.route('/api/wishlist/<int:product_id>', methods=['DELETE'])
# @api_login_required
# def api_wishlist_detail(product_id):
#     cursor.execute("DELETE FROM wishlist WHERE user_id=%s AND product_id=%s", (session['user_id'], product_id))
#     db.commit()
#     return jsonify({"message":"Berhasil di hapus"})

# @app.route('/api/admin/products', methods=['GET'])
# @admin_required
# def api_admin_products():
#     cursor.execute("SELECT * FROM products")
#     return jsonify(cursor.fetchall())

# @app.route('/api/admin/products', methods=['POST'])
# @admin_required
# def api_add_product():
#     data = request.json
#     name = data['name']
#     price = data['price']
#     stock = data['stock']
#     description = data.get('description','')
#     cursor.execute("INSERT INTO products (name, price, stock, description) VALUES (%s,%s,%s,%s)",
#                    (name, price, stock, description))
#     db.commit()
#     return jsonify({"message":"Berhasil di tambahkan"}), 201

# @app.route('/api/admin/products/<int:id>', methods=['PUT'])
# @admin_required
# def api_edit_product(id):
#     data = request.json
#     name = data['name']
#     price = data['price']
#     stock = data['stock']
#     description = data.get('description','')
#     cursor.execute("UPDATE products SET name=%s, price=%s, stock=%s, description=%s WHERE id=%s",
#                    (name, price, stock, description, id))
#     db.commit()
#     return jsonify({"message":"Berhasil di Update"})

# # Hapus produk (Admin)
# @app.route('/api/admin/products/<int:id>', methods=['DELETE'])
# @admin_required
# def api_delete_product(id):
#     cursor.execute("DELETE FROM products WHERE id=%s", (id,))
#     db.commit()
#     return jsonify({"message":"Berhasil di hapus"})

# # Update status order admin via API
# @app.route('/api/admin/orders/<int:id>', methods=['PUT'])
# @admin_required
# def api_admin_update_order(id):
#     data = request.json
#     status = data.get('status','pending')
#     cursor.execute("UPDATE orders SET status=%s WHERE id=%s", (status, id))
#     db.commit()
#     return jsonify({"message":" Berhasil di Update"})

# @app.route('/api/admin/stock/<int:id>', methods=['PUT'])
# @admin_required
# def api_admin_update_stock(id):
#     data = request.json
#     jumlah = int(data.get('jumlah',0))
#     aksi = data.get('aksi','tambah')
#     if aksi=='tambah':
#         cursor.execute("UPDATE products SET stock = stock + %s WHERE id=%s", (jumlah, id))
#     else:
#         cursor.execute("UPDATE products SET stock = GREATEST(stock - %s,0) WHERE id=%s", (jumlah,id))
#     db.commit()
#     return jsonify({"message":" Berhasil di Update"})

# if __name__ == '__main__':
#     app.run(debug=True)