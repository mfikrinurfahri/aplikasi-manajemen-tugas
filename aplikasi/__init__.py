
from flask import Flask
from aplikasi.database import membuat_tabel


def membuat_aplikasi():
    app = Flask(__name__)

    membuat_tabel()

    from aplikasi.routes import rute_tugas
    app.register_blueprint(rute_tugas, url_prefix="/api")

    return app
