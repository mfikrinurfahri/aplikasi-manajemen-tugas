
import sqlite3
from aplikasi.database import membuat_koneksi
from aplikasi.tugas import Tugas


class PengelolaTugas:

    def tambah_tugas(self, judul, deskripsi):
        try:
            koneksi = membuat_koneksi()

            koneksi.execute(
                "INSERT INTO tugas (judul, deskripsi) VALUES (?, ?)",
                (judul, deskripsi)
            )

            koneksi.commit()
            koneksi.close()

            return True

        except sqlite3.Error as error:
            print("Gagal menambahkan tugas:", error)
            return False

    def lihat_semua_tugas(self):
        try:
            koneksi = membuat_koneksi()

            data = koneksi.execute(
                "SELECT * FROM tugas ORDER BY id DESC"
            ).fetchall()

            koneksi.close()

            daftar_tugas = []

            for item in data:
                tugas = Tugas(
                    item["id"],
                    item["judul"],
                    item["deskripsi"],
                    item["status"]
                )

                daftar_tugas.append(tugas.mendapatkan_data())

            return daftar_tugas

        except sqlite3.Error as error:
            print("Gagal mengambil tugas:", error)
            raise

    def hapus_tugas(self, id_tugas):
        try:
            koneksi = membuat_koneksi()

            hasil = koneksi.execute(
                "DELETE FROM tugas WHERE id = ?",
                (id_tugas,)
            )

            koneksi.commit()
            jumlah_dihapus = hasil.rowcount
            koneksi.close()

            return jumlah_dihapus > 0

        except sqlite3.Error as error:
            print("Gagal menghapus tugas:", error)
            return False

    def ubah_status(self, id_tugas, status):
        try:
            koneksi = membuat_koneksi()

            hasil = koneksi.execute(
                "UPDATE tugas SET status = ? WHERE id = ?",
                (status, id_tugas)
            )

            koneksi.commit()
            jumlah_diubah = hasil.rowcount
            koneksi.close()

            return jumlah_diubah > 0

        except sqlite3.Error as error:
            print("Gagal mengubah status:", error)
            return False
