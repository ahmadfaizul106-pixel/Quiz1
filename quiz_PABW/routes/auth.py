from flask import Blueprint, request, jsonify
from models.db import mysql
from flask_jwt_extended import create_access_token
import bcrypt

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['POST'])
def register():

    data = request.json

    nama = data['nama']
    email = data['email']
    password = data['password']

    hashed = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )

    cur = mysql.connection.cursor()

    cur.execute(
        """
        INSERT INTO users(nama,email,password)
        VALUES(%s,%s,%s)
        """,
        (nama,email,hashed)
    )

    mysql.connection.commit()

    cur.close()

    return jsonify({
        "message":"Register berhasil"
    }
)

@auth.route('/login', methods=['POST'])
def login():

    data = request.json

    email = data['email']
    password = data['password']

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
    )

    user = cur.fetchone()

    if user:

        password_db = user[3]

        if bcrypt.checkpw(
            password.encode('utf-8'),
            password_db.encode('utf-8')
        ):

            token = create_access_token(
                identity=user[0]
            )

            return jsonify({
                "token": token
            })

    return jsonify({
        "message":"Login gagal"
    }),401