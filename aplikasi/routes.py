
from flask import Blueprint, request, jsonify
from aplikasi.pengelola import PengelolaTugas

rute_tugas = Blueprint("tugas", __name__)
pengelola = PengelolaTugas()


# API untuk melihat semua tugas
@rute_tugas.route("/tugas", methods=["GET"])
def lihat_tugas():
    daftar = pengelola.lihat_semua_tugas()

    return jsonify({
        "status": "berhasil",
        "data": daftar
    }), 200


# API untuk menambahkan tugas
@rute_tugas.route("/tugas", methods=["POST"])
def tambah_tugas():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "gagal",
            "pesan": "Data JSON wajib dikirim"
        }), 400

    judul = data.get("judul")
    deskripsi = data.get("deskripsi", "")

    if not judul or not judul.strip():
        return jsonify({
            "status": "gagal",
            "pesan": "Judul tugas wajib diisi"
        }), 400

    pengelola.tambah_tugas(judul.strip(), deskripsi)

    return jsonify({
        "status": "berhasil",
        "pesan": "Tugas berhasil ditambahkan"
    }), 201


# API untuk menghapus tugas
@rute_tugas.route("/tugas/<int:id_tugas>", methods=["DELETE"])
def hapus_tugas(id_tugas):
    berhasil = pengelola.hapus_tugas(id_tugas)

    if not berhasil:
        return jsonify({
            "status": "gagal",
            "pesan": "Tugas tidak ditemukan"
        }), 404

    return jsonify({
        "status": "berhasil",
        "pesan": "Tugas berhasil dihapus"
    }), 200


# API untuk mengubah status tugas
@rute_tugas.route("/tugas/<int:id_tugas>", methods=["PUT"])
def ubah_status(id_tugas):
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "gagal",
            "pesan": "Data JSON wajib dikirim"
        }), 400

    status = data.get("status")

    if status not in ["Belum selesai", "Selesai"]:
        return jsonify({
            "status": "gagal",
            "pesan": "Status harus Belum selesai atau Selesai"
        }), 400

    berhasil = pengelola.ubah_status(id_tugas, status)

    if not berhasil:
        return jsonify({
            "status": "gagal",
            "pesan": "Tugas tidak ditemukan"
        }), 404

    return jsonify({
        "status": "berhasil",
        "pesan": "Status tugas berhasil diubah"
    }), 200
