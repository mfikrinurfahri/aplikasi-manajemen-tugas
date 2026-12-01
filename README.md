# Aplikasi Manajemen Tugas (To-Do List)

## Deskripsi
Aplikasi Manajemen Tugas merupakan aplikasi berbasis REST API
yang digunakan untuk mengelola daftar tugas.

## Teknologi
- Python
- Flask
- SQLite
- REST API
- JSON
- Docker

## Fitur
- Menambahkan tugas
- Melihat daftar tugas
- Mengubah status tugas
- Menghapus tugas

## Daftar Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /api/tugas | Melihat semua tugas |
| POST | /api/tugas | Menambahkan tugas |
| PUT | /api/tugas/{id} | Mengubah status tugas |
| DELETE | /api/tugas/{id} | Menghapus tugas |

## Format Data JSON

Contoh data untuk menambahkan tugas:

{
  "judul": "Belajar Python",
  "deskripsi": "Mempelajari REST API"
}

## Cara Menjalankan
Jalankan perintah:

python run.py