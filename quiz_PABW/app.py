from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS

from models.db import mysql

from routes.auth import auth
from routes.ruangan import ruangan
from routes.peminjaman import peminjaman

app = Flask(__name__)

CORS(app)

app.config.from_pyfile('config.py')

mysql.init_app(app)

jwt = JWTManager(app)

app.register_blueprint(auth)
app.register_blueprint(ruangan)
app.register_blueprint(peminjaman)

if __name__ == "__main__":
    app.run(debug=True)