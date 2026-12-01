# \# Aplikasi Manajemen Tugas (To-Do List)

# 

# \## 1. Identitas Mahasiswa

# 

# \- Nama: Muhammad Fikri Nur Fahri

# \- Program Studi: Sistem Informasi

# \- NPM: 2371020017

# \- Mata Kuliah: Pemrograman

# 

# \## 2. Deskripsi Aplikasi

# 

# Aplikasi Manajemen Tugas merupakan aplikasi sederhana berbasis web yang digunakan untuk mencatat dan mengelola tugas harian. Aplikasi dibangun menggunakan Python dan Flask, dengan SQLite sebagai database serta REST API untuk komunikasi data.

# 

# \## 3. Teknologi yang Digunakan

# 

# \- Python 3

# \- Flask

# \- SQLite

# \- REST API

# \- JSON

# \- HTML, CSS, dan JavaScript

# \- Docker

# \- Git dan GitHub

# 

# \## 4. Fitur Aplikasi

# 

# \- Menambahkan tugas.

# \- Melihat daftar tugas.

# \- Mengubah status tugas menjadi selesai.

# \- Menghapus tugas.

# \- Menyimpan data menggunakan SQLite.

# 

# \## 5. Konsep Pemrograman

# 

# \### Fundamental Programming

# \- Variabel dan tipe data.

# \- Operator.

# \- Percabangan.

# \- Perulangan.

# \- Fungsi dan metode.

# \- List dan Dictionary.

# 

# \### Object-Oriented Programming (OOP)

# \- Encapsulation: menggunakan atribut privat pada class Item dan Tugas.

# \- Inheritance: class Tugas mewarisi class Item.

# 

# \## 6. Struktur Folder

# 

# ```text

# aplikasi-manajemen-tugas/

# ├── aplikasi/

# │   ├── \_\_init\_\_.py

# │   ├── database.py

# │   ├── pengelola.py

# │   ├── routes.py

# │   └── tugas.py

# ├── static/

# │   ├── style.css

# │   └── script.js

# ├── templates/

# │   └── index.html

# ├── Dockerfile

# ├── .dockerignore

# ├── .gitignore

# ├── requirements.txt

# ├── run.py

# └── README.md

# ```

# 

# \## 7. Endpoint REST API

# 

# | Method | Endpoint | Fungsi |

# |---|---|---|

# | GET | /api/tugas | Melihat semua tugas |

# | POST | /api/tugas | Menambahkan tugas |

# | PUT | /api/tugas/{id} | Mengubah status tugas |

# | DELETE | /api/tugas/{id} | Menghapus tugas |

# 

# \### Contoh Data JSON

# 

# ```json

# {

# &#x20; "judul": "Belajar Python",

# &#x20; "deskripsi": "Mempelajari REST API"

# }

# ```

# 

# \## 8. Penanganan Kesalahan API

# 

# Aplikasi memiliki validasi data dan pesan kesalahan agar pengguna mengetahui penyebab kegagalan permintaan.

# 

# | HTTP Status | Keterangan |

# |---|---|

# | 200 | Permintaan berhasil |

# | 201 | Data berhasil ditambahkan |

# | 400 | Data yang dikirim tidak valid |

# | 404 | Tugas tidak ditemukan |

# 

# \## 9. Cara Menjalankan Aplikasi Secara Lokal

# 

# 1\. Aktifkan virtual environment.

# 2\. Instal dependensi:

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# 3\. Jalankan aplikasi:

# 

# ```bash

# python run.py

# ```

# 

# 4\. Buka browser:

# 

# ```text

# http://127.0.0.1:5000/

# ```

# 

# \## 10. Menjalankan Aplikasi Menggunakan Docker

# 

# Membangun Docker Image:

# 

# ```bash

# docker build -t aplikasi-manajemen-tugas .

# ```

# 

# Menjalankan Container:

# 

# ```bash

# docker run -d -p 5000:5000 --name todo-container aplikasi-manajemen-tugas

# ```

# 

# Memeriksa Container:

# 

# ```bash

# docker ps

# ```

# 

# Mengakses aplikasi:

# 

# ```text

# http://127.0.0.1:5000/

# ```

# 

# Mengakses API:

# 

# ```text

# http://127.0.0.1:5000/api/tugas

# ```

# 

# \## 11. Repository GitHub

# 

# https://github.com/mfikrinurfahri/aplikasi-manajemen-tugas

# 

# \## 12. Video Demonstrasi

# 

# \[Masukkan tautan Google Drive video demonstrasi setelah selesai direkam.]

