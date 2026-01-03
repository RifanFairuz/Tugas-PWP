from flask import render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import os
from models.product_model import (
    get_all_products, get_product_by_id,
    create_product, update_product, delete_product
)
from middlewares.auth_middleware import admin_required

UPLOAD_FOLDER = 'static/image/'

def admin_products():
    products = get_all_products()
    return render_template('admin/products.html', products=products)

def admin_add_product():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        stock = request.form['stock']
        description = request.form.get('description','')
        image_file = request.files.get('image')

        filename = ''
        if image_file and image_file.filename:
            filename = secure_filename(image_file.filename)
            image_file.save(os.path.join(UPLOAD_FOLDER, filename))

        create_product(name, price, stock, description, filename)
        flash("Berhasil di tambahkan", "success")
        return redirect(url_for('admin_products'))

    return render_template('admin/add_product.html')

def admin_edit_product(product_id):
    product = get_product_by_id(product_id)

    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        stock = request.form['stock']
        description = request.form.get('description','')

        image_file = request.files.get('image')
        filename = None
        if image_file and image_file.filename:
            filename = secure_filename(image_file.filename)
            image_file.save(os.path.join(UPLOAD_FOLDER, filename))

        update_product(product_id, name, price, stock, description, filename)
        flash("Berhasil di Update", "success")
        return redirect(url_for('admin_products'))

    return render_template('admin/edit_product.html', product=product)

def admin_delete_product(product_id):
    delete_product(product_id)
    flash("Berhasil di hapus", "warning")
    return redirect(url_for('admin_products'))

@admin_required
def api_edit_product(id):
    product = get_product_by_id(id)
    if not product:
        return jsonify({"status":"error","message":"Produk tidak ditemukan"}), 404

    data = request.json
    name = data.get('name', product['name'])
    price = data.get('price', product['price'])
    stock = data.get('stock', product['stock'])
    description = data.get('description', product.get('description',''))

    update_product(id, name, price, stock, description)
    return jsonify({"status":"success","message":"Produk berhasil diperbarui"})

@admin_required
def api_delete_product(id):
    product = get_product_by_id(id)
    if not product:
        return jsonify({"status":"error","message":"Produk tidak ditemukan"}), 404

    delete_product(id)
    return jsonify({"status":"success","message":"Produk berhasil dihapus"})
