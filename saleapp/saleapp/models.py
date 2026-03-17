from sqlalchemy import  Column, Integer, String, Text, Boolean, Float, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship, backref
from saleapp import db, app
from enum import Enum as UserEnum
from flask_login import UserMixin
from datetime import datetime

class UserRole(UserEnum):
    USER = 1
    ADMIN = 2

class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key= True, autoincrement= True)


class Category(BaseModel):
    __tablename__ = 'category'

    name = Column(String(50), nullable = False)
    products = relationship('Product', backref='category', lazy= True)

    def __str__(self):
        return self.name


prod_tag = db.Table('prod_tag',
                    Column('product_id', Integer, ForeignKey('product.id'), primary_key=True),
                    Column('tag_id',Integer, ForeignKey('tag.id'), primary_key=True))


class Product(BaseModel):
    name = Column(String(50), nullable=False)
    description = Column(Text)
    price = Column(Float, default = 0)
    image = Column(String(500))
    active = Column(Boolean, default = True)
    category_id = Column(Integer, ForeignKey(Category.id), nullable=False)
    details = relationship('ReceiptDetails', backref='product', lazy= True)
    tags = relationship('Tag', secondary= 'prod_tag', lazy='subquery', backref=backref('products', lazy=True))
    comments = relationship('Comment', backref='product', lazy=True)

    def __str__(self):
        return self.name


class Tag(BaseModel):
    name = Column(String(50), nullable=False, unique=True)

    def __str__(self):
        return self.name

class User(BaseModel, UserMixin):
    name = Column(String(50), nullable= False)
    username = Column(String(50), nullable = False)
    password = Column(String(50), nullable= False)
    avatar = Column(String(500), nullable= False)
    active = Column(Boolean, default = True)
    user_role = Column(Enum(UserRole), default= UserRole.USER)
    receipts = relationship('Receipt', backref='user', lazy= True)
    comments = relationship('Comment', backref='user', lazy=True)

    def __str__(self):
        return  self.name


class Receipt(BaseModel):
    created_date = Column(DateTime, default = datetime.now())
    user_id = Column(Integer, ForeignKey(User.id), nullable= False)
    details = relationship('ReceiptDetails', backref='receipt', lazy= True)


class ReceiptDetails(BaseModel):
    quantity = Column(Integer, default = 0)
    price = Column(Float, default = 0)
    product_id = Column(Integer, ForeignKey(Product.id), nullable = False)
    receipt_id = Column(Integer, ForeignKey(Receipt.id), nullable = False)

class Comment(BaseModel):
    content = Column(String(255), nullable=False)
    created_date = Column(DateTime, default=datetime.now())
    user_id = Column(Integer, ForeignKey(User.id), nullable=False)
    product_id = Column(Integer, ForeignKey(Product.id), nullable=False)

    def __str__(self):
        return self.content

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        c1 = Category(name = 'Điện thoại')
        c2 = Category(name = 'Máy tính bảng')
        c3 = Category(name = 'Phụ kiện')
        db.session.add_all([c1,c2,c3])
        db.session.commit()
        p1 = Product(name = "Iphone 16",price = 30000, description = "Apple, 128GB", image = "https://res.cloudinary.com/dqe19i7og/image/upload/v1730955526/apple-iphone-16-ultramarine_jj1lxj.webp", category_id = 1)
        p2 = Product(name = "Iphone 16 promax",price = 35000, description = "Apple, 128GB", image = "https://res.cloudinary.com/dqe19i7og/image/upload/v1730955577/apple-iphone-16-pro-max-desert-titanium_dejeed.webp", category_id = 1)
        p3 = Product(name = "Ipad pro",price = 25000, description = "Apple, 128GB", image = "https://res.cloudinary.com/dqe19i7og/image/upload/v1730955789/refurb-ipad-pro-12-wifi-spacegray-2021_roqke5.jpg", category_id = 2)
        p4 = Product(name = "Macbook air",price = 20000, description = "Apple, 128GB", image = "https://res.cloudinary.com/dqe19i7og/image/upload/v1730955769/mba13-midnight-select-202402_nxgqza.jpg", category_id = 3)
        p5 = Product(name = "Macbook pro",price = 40000, description = "Apple, 128GB", image = "https://res.cloudinary.com/dqe19i7og/image/upload/v1730955755/mbp14-spaceblack-select-202410_zkp1xy.jpg", category_id = 3)
        db.session.add_all([p1,p2,p3,p4,p5])
        db.session.commit()
        import hashlib
        password = str(hashlib.md5('Admin@123'.encode('utf-8')).hexdigest())

        u = User(name = 'Tung', username = 'admin', password = password,
                 avatar ='https://res.cloudinary.com/dqe19i7og/image/upload/v1731659931/pngtree-account-avatar-user-abstract-circle-background-flat-color-icon-png-image_1650938_xqovwm.jpg',
                 user_role = UserRole.ADMIN)
        db.session.add(u)
        db.session.commit()
