from flask import render_template, request
from models.product_model import (
    get_all_products, get_product_by_id, search_products
)

def index():
    products = get_all_products()
    return render_template('index.html', products=products)

def product_detail(product_id):
    product = get_product_by_id(product_id)
    return render_template('product_detail.html', product=product)

def search():
    keyword = request.args.get('q','')
    products = search_products(keyword)
    return render_template('home.html', products=products)
