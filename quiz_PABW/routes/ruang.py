from flask import Blueprint, request, jsonify
from models.db import mysql
from flask_jwt_extended import jwt_required

ruangan = Blueprint('ruangan', __name__)

@ruangan.route('/ruangan', methods=['POST'])
@jwt_required()
def tambah_ruangan():

    data = request.json

    cur = mysql.connection.cursor()

    cur.execute(
        """
        INSERT INTO ruangan
        (nama_ruangan,lokasi,kapasitas)
        VALUES(%s,%s,%s)
        """,
        (
            data['nama_ruangan'],
            data['lokasi'],
            data['kapasitas']
        )
    )

    mysql.connection.commit()

    return jsonify({
        "message":"Data berhasil ditambah"
    }
)

@ruangan.route('/ruangan', methods=['GET'])
def semua_ruangan():

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM ruangan"
    )

    data = cur.fetchall()

    return jsonify(data)

