from flask import Blueprint, request, jsonify
from models.db import mysql
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

peminjaman = Blueprint(
    'peminjaman',
    __name__
)

@peminjaman.route('/peminjaman',
methods=['POST'])
@jwt_required()
def pinjam():

    user_id = get_jwt_identity()

    data = request.json

    cur = mysql.connection.cursor()

    cur.execute(
        """
        INSERT INTO peminjaman
        (
            user_id,
            ruangan_id,
            tanggal_pinjam
        )
        VALUES(%s,%s,%s)
        """,
        (
            user_id,
            data['ruangan_id'],
            data['tanggal_pinjam']
        )
    )

    mysql.connection.commit()

    return jsonify({
        "message":"Menunggu persetujuan"
    }
)

@peminjaman.route(
'/peminjaman/<int:id>',
methods=['PUT']
)
@jwt_required()
def approve(id):

    status = request.json['status']

    cur = mysql.connection.cursor()

    cur.execute(
        """
        UPDATE peminjaman
        SET status=%s
        WHERE id=%s
        """,
        (status,id)
    )

    mysql.connection.commit()

    return jsonify({
        "message":"Status berhasil diubah"
    }
)

@peminjaman.route('/riwayat')
@jwt_required()
def riwayat():

    user_id = get_jwt_identity()

    cur = mysql.connection.cursor()

    cur.execute(
        """
        SELECT
        peminjaman.id,
        ruangan.nama_ruangan,
        peminjaman.tanggal_pinjam,
        peminjaman.status

        FROM peminjaman

        JOIN ruangan
        ON peminjaman.ruangan_id =
        ruangan.id

        WHERE user_id=%s
        """,
        (user_id,)
    )

    data = cur.fetchall()

    return jsonify(data)