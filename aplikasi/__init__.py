
from flask import Flask, render_template
from aplikasi.database import membuat_tabel


def membuat_aplikasi():
    app = Flask(__name__, template_folder="../templates", static_folder="../static")

    membuat_tabel()

    @app.route("/")
    def halaman_utama():
        return render_template("index.html")

    from aplikasi.routes import rute_tugas
    app.register_blueprint(rute_tugas, url_prefix="/api")

    return app
