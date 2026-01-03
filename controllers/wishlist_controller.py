from flask import redirect, url_for, session, jsonify
from models.wishlist_model import (
    get_wishlist, add_to_wishlist, remove_from_wishlist
)

def wishlist():
    items = get_wishlist(session['user_id'])
    return jsonify(items)

def add_wishlist(product_id):
    add_to_wishlist(session['user_id'], product_id)
    return redirect(url_for('home'))

def remove_wishlist(product_id):
    remove_from_wishlist(session['user_id'], product_id)
    return redirect(url_for('wishlist'))

def api_delete_wishlist(product_id):
    remove_from_wishlist(session['user_id'], product_id)
    return jsonify({"message": "Berhasil di hapus"})