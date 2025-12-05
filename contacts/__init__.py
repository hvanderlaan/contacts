import configparser
from flask import Flask
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from os import path

''' Flask initializor '''

db: object = SQLAlchemy()
DB_NAME: str = 'database.db'

def create_app() -> None:
    app: object = Flask(__name__)
    
    config: object = configparser.ConfigParser()
    config.read('contacts/.env')
    secret: str = config['flask']['secret']
    
    app.config['SECRET_KEY'] = secret
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'
    db.init_app(app)

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User
    with app.app_context():
        db.create_all()
    
    login_manager: object = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app


def create_database(app):
    if not path.exists('contacts/' + DB_NAME):
        db.create_all(app=app)
        print('Created Database!')