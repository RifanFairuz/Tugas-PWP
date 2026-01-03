from flask import Flask
from middlewares.auth_middleware import login_required, admin_required

from controllers.auth_controller import login, register, logout, api_login
from controllers.product_controller import index, product_detail, search
from controllers.profile_controller import profile, update_profile_action
from controllers.cart_controller import cart, add_cart, update_cart, remove_cart
from controllers.wishlist_controller import wishlist, add_wishlist, remove_wishlist
from controllers.cart_controller import api_update_cart, api_delete_cart
from controllers.wishlist_controller import api_delete_wishlist
from controllers.order_controller import api_update_order, api_delete_order
from controllers.admin.admin_product_controller import api_edit_product, api_delete_product
from controllers.order_controller import (
    checkout, process_checkout, orders,
    order_detail, cancel_order, api_orders
)

from controllers.admin.admin_auth_controller import admin_login, admin_logout
from controllers.admin.dashboard_controller import admin_dashboard
from controllers.admin.admin_product_controller import (
    admin_products, admin_add_product,
    admin_edit_product, admin_delete_product
)
from controllers.admin.admin_stock_controller import update_product_stock
from controllers.admin.admin_order_controller import admin_orders, admin_update_order

app = Flask(__name__)
app.secret_key = "secretkey123"

app.add_url_rule('/', 'index', index)
app.add_url_rule('/login', 'login', login, methods=['GET','POST'])
app.add_url_rule('/register', 'register', register, methods=['GET','POST'])
app.add_url_rule('/logout', 'logout', logout)

app.add_url_rule('/product/<int:product_id>', 'product_detail', product_detail)
app.add_url_rule('/search', 'search', search)

app.add_url_rule('/profile', 'profile', login_required(profile))
app.add_url_rule('/profile/update', 'update_profile', login_required(update_profile_action), methods=['POST'])

app.add_url_rule('/cart', 'cart', login_required(cart))
app.add_url_rule('/cart/add/<int:product_id>', 'add_cart', login_required(add_cart))
app.add_url_rule('/cart/update', 'update_cart', login_required(update_cart), methods=['POST'])
app.add_url_rule('/cart/remove/<int:product_id>', 'remove_cart', login_required(remove_cart))

app.add_url_rule('/wishlist', 'wishlist', login_required(wishlist))
app.add_url_rule('/wishlist/add/<int:product_id>', 'add_wishlist', login_required(add_wishlist))
app.add_url_rule('/wishlist/remove/<int:product_id>', 'remove_wishlist', login_required(remove_wishlist))

app.add_url_rule('/checkout', 'checkout', login_required(checkout))
app.add_url_rule('/checkout/process', 'process_checkout', login_required(process_checkout), methods=['POST'])
app.add_url_rule('/orders', 'orders', login_required(orders))
app.add_url_rule('/orders/<int:order_id>', 'order_detail', login_required(order_detail))
app.add_url_rule('/orders/cancel/<int:order_id>', 'cancel_order', login_required(cancel_order))

app.add_url_rule('/api/login', 'api_login', api_login, methods=['POST'])
app.add_url_rule('/api/orders', 'api_orders', login_required(api_orders))
app.add_url_rule('/api/cart/<int:product_id>', 'api_update_cart', api_update_cart, methods=['PUT'])
app.add_url_rule('/api/cart/<int:product_id>', 'api_delete_cart', api_delete_cart, methods=['DELETE'])

app.add_url_rule('/api/wishlist/<int:product_id>', 'api_delete_wishlist', api_delete_wishlist, methods=['DELETE'])
app.add_url_rule('/api/orders/<int:order_id>', 'api_update_order', api_update_order, methods=['PUT'])
app.add_url_rule('/api/orders/<int:order_id>', 'api_delete_order', api_delete_order, methods=['DELETE'])
app.add_url_rule('/admin/login', 'admin_login', admin_login, methods=['GET','POST'])
app.add_url_rule('/admin/logout', 'admin_logout', admin_logout)

app.add_url_rule('/admin/dashboard', 'admin_dashboard', admin_required(admin_dashboard))
app.add_url_rule('/admin/products', 'admin_products', admin_required(admin_products))
app.add_url_rule('/admin/products/add', 'admin_add_product', admin_required(admin_add_product), methods=['GET','POST'])
app.add_url_rule('/admin/products/edit/<int:product_id>', 'admin_edit_product', admin_required(admin_edit_product), methods=['GET','POST'])
app.add_url_rule('/admin/products/delete/<int:product_id>', 'admin_delete_product', admin_required(admin_delete_product))
app.add_url_rule('/admin/products/stock/<int:product_id>', 'update_product_stock', admin_required(update_product_stock), methods=['POST'])

app.add_url_rule('/admin/orders', 'admin_orders', admin_required(admin_orders))
app.add_url_rule('/admin/orders/update/<int:order_id>', 'admin_update_order', admin_required(admin_update_order), methods=['POST'])

if __name__ == "__main__":
    app.run(debug=True)
