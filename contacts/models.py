from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(250))
    first_name = db.Column(db.String(150))


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80))
    street = db.Column(db.String(80))
    number = db.Column(db.String(5))
    zipcode = db.Column(db.String(8))
    city = db.Column(db.String(80))
    tel = db.Column(db.String(15))
    email = db.Column(db.String(150))