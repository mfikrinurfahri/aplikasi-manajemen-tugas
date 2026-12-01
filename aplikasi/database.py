
import sqlite3

def membuat_koneksi():
    koneksi = sqlite3.connect("tugas.db")
    koneksi.row_factory = sqlite3.Row
    return koneksi


def membuat_tabel():
    koneksi = membuat_koneksi()

    koneksi.execute("""
        CREATE TABLE IF NOT EXISTS tugas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            deskripsi TEXT,
            status TEXT DEFAULT 'Belum selesai'
        )
    """)

    koneksi.commit()
    koneksi.close()

    print("Database berhasil dibuat!")
