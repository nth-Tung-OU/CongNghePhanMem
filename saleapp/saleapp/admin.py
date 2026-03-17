from saleapp.models import Category, Product, Tag
from saleapp import db, app, dao
from flask_admin import Admin, BaseView, expose, AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from wtforms import TextAreaField
from wtforms.widgets import TextArea
from flask import request, redirect
from flask_login import logout_user

class CKTextAreaWidget(TextArea):
    def __call__(self, field, **kwargs):
        if kwargs.get('class'):
            kwargs['class'] += ' ckeditor'
        else:
            kwargs.setdefault('class', 'ckeditor')
        return super(CKTextAreaWidget, self).__call__(field, **kwargs)


class CKTextAreaField(TextAreaField):
    widget = CKTextAreaWidget()


class MessageAdmin(ModelView):
    extra_js = ['//cdn.ckeditor.com/4.6.0/standard/ckeditor.js']

    form_overrides = {
        'body': CKTextAreaField
    }


class CategoryView(ModelView):
    column_list = ['name', 'products']

    def is_accessible(self):
        return current_user.is_authenticated


class ProductView(ModelView):
    column_searchable_list = ['name', 'description']
    column_filters = ['name', 'price']
    can_view_details = True
    can_export = True
    can_set_page_size = True
    column_exclude_list = ['image']
    column_labels = {
        'name': 'Tên sản phẩm',
        'description': 'Mô tả',
        'price': 'Giá'
    }
    extra_js = ['//cdn.ckeditor.com/4.6.0/standard/ckeditor.js']
    form_overrides = {
        'description': CKTextAreaField
    }
    def is_accessible(self):
        return current_user.is_authenticated


class StatsView(BaseView):
    @expose('/')
    def __index__(self):
        stats = dao.stats_revenue(kw = request.args.get('kw'),from_date=request.args.get('from_date'), to_date=request.args.get('to_date'))
        return self.render('admin/stats.html', stats = stats)

    def is_accessible(self):
        return current_user.is_authenticated

class AdminView(AdminIndexView):
    @expose('/')
    def index(self):
        stats=dao.count_product_by_cate()
        return self.render('admin/index.html', stats = stats)

class LogoutView(BaseView):
    @expose('/')
    def __index__(self):
        logout_user()
        return redirect('/admin')

    def is_accessible(self):
        return current_user.is_authenticated

class TagView(ModelView):

    def is_accessible(self):
        return current_user.is_authenticated

admin = Admin(app=app, name='Quản trị bán hàng', template_mode='bootstrap4', index_view= AdminView())
admin.add_view(CategoryView(Category, db.session, name='Danh mục'))
admin.add_view(TagView(Tag, db.session, name='Tag'))
admin.add_view(ProductView(Product, db.session, name='Sản phẩm'))
admin.add_view(StatsView(name='Thống kê'))
admin.add_view(LogoutView(name='Đăng xuất'))
