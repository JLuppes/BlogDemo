import os
from flask import Flask, render_template, render_template_string, redirect, url_for
from flask_security import Security, SQLAlchemyUserDatastore, auth_required, hash_password
from flask_login import logout_user, login_required, LoginManager
from flask_security.models import fsqla_v3 as fsqla
from model import db, admin, User, Role

app = Flask(__name__)
login_manager = LoginManager()

app.config['SECRET_KEY'] = os.environ.get(
    "SECRET_KEY", 'gGFiboucvWcHk3arWfdM7_G8L9yYT4Q67GMmIYgYrfY')
app.config['SECURITY_PASSWORD_SALT'] = os.environ.get(
    "SECURITY_PASSWORD_SALT", '263042293017792345566021324590283094580')


# have session and remember cookie be samesite (flask/flask_login)
app.config["REMEMBER_COOKIE_SAMESITE"] = "strict"
app.config["SESSION_COOKIE_SAMESITE"] = "strict"

app.config["SECURITY_REGISTERABLE"] = True

# Use an in-memory db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://'
# As of Flask-SQLAlchemy 2.4.0 it is easy to pass in options directly to the
# underlying engine. This option makes sure that DB connections from the
# pool are still valid. Important for entire application since
# many DBaaS options automatically close idle connections.
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_pre_ping": True,
}
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize the db and admin objects with app context
db.init_app(app)
admin.init_app(app)
login_manager.init_app(app)


# Setup Flask-Security
user_datastore = SQLAlchemyUserDatastore(db, User, Role)
security = Security(app, user_datastore)


@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/user')
@auth_required()
def userPage():
    return render_template('user.html')


# one time setup
with app.app_context():
    # Create User to test with
    db.create_all()
    if not security.datastore.find_user(email="test@me.com"):
        security.datastore.create_user(
            email="test@me.com", password=hash_password("password"))
    db.session.commit()

if __name__ == '__main__':
    app.run()
