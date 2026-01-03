from flask import render_template
from models.product_model import get_all_products
from models.order_model import get_all_orders

def admin_dashboard():
    products = get_all_products()
    orders = get_all_orders()
    return render_template(
        'admin/dashboard.html',
        total_products=len(products),
        total_orders=len(orders)
    )
