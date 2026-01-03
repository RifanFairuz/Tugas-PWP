from flask import redirect, url_for, session, request, jsonify
from models.cart_model import (
    get_cart, add_to_cart, update_cart_quantity,
    remove_from_cart
)

def cart():
    items = get_cart(session['user_id'])
    return jsonify(items)

def add_cart(product_id):
    add_to_cart(session['user_id'], product_id, 1)
    return redirect(url_for('home'))

def update_cart():
    data = request.json
    update_cart_quantity(
        session['user_id'],
        data['product_id'],
        data['quantity']
    )
    return jsonify({"message": "Berhasil di Update"})

def remove_cart(product_id):
    remove_from_cart(session['user_id'], product_id)
    return redirect(url_for('cart'))

def api_update_cart(product_id):
    data = request.json
    update_cart_quantity(session['user_id'], product_id, data['quantity'])
    return jsonify({"message": "Berhasil di Update"})

def api_delete_cart(product_id):
    remove_from_cart(session['user_id'], product_id)
    return jsonify({"message": "Berhasil di hapus"})