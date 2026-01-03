from flask import render_template, redirect, url_for, request, flash
from models.order_model import get_all_orders, update_order_status

def admin_orders():
    orders = get_all_orders()
    return render_template('admin/orders.html', orders=orders)

def admin_update_order(order_id):
    status = request.form['status']
    update_order_status(order_id, status)
    flash("Berhasil di Update", "success")
    return redirect(url_for('admin_orders'))
