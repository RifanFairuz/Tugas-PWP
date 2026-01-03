from flask import render_template, request, redirect, url_for, session, flash, jsonify
from models.order_model import (
    create_order, get_orders_by_user, delete_order
)
from models.product_model import get_product_by_id, reduce_stock
from models.cart_model import get_cart, clear_cart

def checkout():
    cart_items = get_cart(session['user_id'])
    return render_template('checkout.html', cart=cart_items)

def process_checkout():
    cart_items = get_cart(session['user_id'])
    payment_method = request.form['payment_method']
    address = request.form['address']

    user_name = request.form['name']
    user_email = request.form['email']
    user_phone = request.form['phone']

    total_all = 0

    for item in cart_items:
        total = create_order(
            session['user_id'],
            item['name'],
            item['quantity'],
            item['price'],
            payment_method,
            address,
            user_name,
            user_email,
            user_phone
        )
        reduce_stock(item['id'], item['quantity'])
        total_all += total

    clear_cart(session['user_id'])
    flash("Berhasil di Checkout", "success")
    return redirect(url_for('orders'))

def orders():
    orders = get_orders_by_user(session['user_id'])
    return render_template('orders.html', orders=orders)

def cancel_order(order_id):
    delete_order(order_id, session['user_id'])
    flash("Pesanan dibatalkan", "warning")
    return redirect(url_for('orders'))

def api_orders():
    orders = get_orders_by_user(session['user_id'])
    return jsonify(orders)

def api_update_order(order_id):
    data = request.json
    status = data.get('status', 'pending')
    create_order(None, None, None, None, None, None, None, None, None, None) 
    from models.order_model import update_order
    update_order(order_id, session['user_id'], status)
    return jsonify({"message": "Berhasil di Update"})

def api_delete_order(order_id):
    delete_order(order_id, session['user_id'])
    return jsonify({"message": "Berhasil di hapus"})