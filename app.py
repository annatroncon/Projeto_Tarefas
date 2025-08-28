from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import loginManager, userMixim, login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash
import os 

#configuração incial
app = Flask(__name__)
app.config['SECRETY_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.bd'
app.config['SQLALCHEMY_TRACK_MODIFICATATIONS'] = falseS
 
 db = SQLAlchemy(app)
#--------------------------------------------------------------
#MODELS
#--------------------------------------------------------------
class User(db.Model)
     id = db.Column(sb.Integer, primary_key=True)
     name =sb.column(db.String(100))
     email = db.cplumn(db.String(100), unique=True, nullable=True)
     password - db.column(db.String(20), nullable_False)
     tasks = db.relationship('task', backref= 'user', lazy=True)

class task(db.Model):
     id =sb.Column(db.Integer, primary_key=True)
     title = db.Column(db.String(150))
     description = db.Column(db.Text)
     status = db.Column(db.String_20, default="pentente")
     user_id = db.Column(db.Integer, db.Foreignkey('user.id'), nullable=False)

if__name__== '__main__':
   if not os.path.exists("database.db"):
     whith app.app_context()
        db.create_all()
    
    app.run(debug=True)

