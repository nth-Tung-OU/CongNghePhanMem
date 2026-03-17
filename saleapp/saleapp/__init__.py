from flask import  Flask
from flask_sqlalchemy import SQLAlchemy
from urllib.parse import quote
from flask_login import LoginManager
import cloudinary
from flask_babelex import Babel

app = Flask(__name__)
app.secret_key = 'sfdafdfsfslkfjlkjsfkldjfskldjfkosjkfjksdfjklfsdklj'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:%s@localhost/saledb?charset=utf8mb4' % quote('Admin@123')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
app.config['CART_KEY'] = 'cart'

cloudinary.config(cloud_name = 'dqe19i7og',
                  api_key = '544847883651533',
                  api_secret='6NlAmRMqu9DrrJ4-78cMYonsw-c')

db = SQLAlchemy(app=app)

login = LoginManager(app=app)

babel = Babel(app = app)

@babel.localeselector
def get_locale():
    return 'vi'