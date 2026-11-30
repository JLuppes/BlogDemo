from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()

class User(db.Model):
    UserID = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), nullable=False)

