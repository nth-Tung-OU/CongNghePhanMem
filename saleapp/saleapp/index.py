from flask_login import login_user, logout_user, current_user, login_required
from flask import render_template, request, redirect, session, jsonify, flash
from saleapp import app, dao, login, admin, utils, controllers
import cloudinary.uploader
from saleapp.decorators import anonymous_user
from saleapp.models import  UserRole


app.add_url_rule('/','index',controllers.index)
app.add_url_rule('/products/<int:product_id>','product-detail',controllers.details)
app.add_url_rule('/login-admin','login-admin',controllers.admin_login,methods=['post'])
app.add_url_rule('/register','register',controllers.register, methods=['get', 'post'])
app.add_url_rule('/login','login_my_user',controllers.login_my_user,methods=['get','post'])
app.add_url_rule('/cart','cart',controllers.cart)
app.add_url_rule('/api/cart','add_to_cart',controllers.add_to_cart, methods = ['post'])
app.add_url_rule('/api/cart/<product_id>','update_cart',controllers.update_cart, methods=['put'])
app.add_url_rule('/api/cart/<product_id>','delete_cart',controllers.delete_cart, methods=['delete'])
app.add_url_rule('/api/pay','pay',controllers.pay)
app.add_url_rule('/products/<product_id>/comments', 'comments', controllers.comments)
app.add_url_rule('/products/<product_id>/comments', 'comment-add', controllers.add_comment, methods=['post'])

@app.context_processor
def common_attribute():
    return{
        "categories": dao.load_categories(),
        "cart": utils.cart_stats(session.get(app.config['CART_KEY']))
    }

@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(user_id)

if __name__ == '__main__':
    with app.app_context():
        app.run(debug=True)