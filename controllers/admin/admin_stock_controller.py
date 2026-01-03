from flask import redirect, url_for, request, flash
from models.product_model import update_stock

def update_product_stock(product_id):
    qty = int(request.form['quantity'])
    action = request.form['action']
    update_stock(product_id, qty, action)
    flash("Berhasil di Update", "success")
    return redirect(url_for('admin_products'))
