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

## Menjalankan Aplikasi Menggunakan Docker

Membangun Docker Image:

docker build -t aplikasi-manajemen-tugas .

Menjalankan Container:

docker run -d -p 5000:5000 --name todo-container aplikasi-manajemen-tugas

Mengakses API:

http://localhost:5000/api/tugas

Memeriksa Container:

docker ps

## Penanganan Kesalahan API

Aplikasi menyediakan validasi dan pesan kesalahan
agar pengguna mengetahui penyebab kegagalan permintaan.

| HTTP Status | Keterangan |
|---|---|
| 200 | Permintaan berhasil |
| 201 | Data berhasil ditambahkan |
| 400 | Data yang dikirim tidak valid |
| 404 | Tugas tidak ditemukan |