# Perpustakaan Mini API

> **Nama:** Andiko
> **Npm:** 2371020034
> **Kelas:** 7 c
> **kelompok kompre:** 3
> **Repositori GitHub:** https://github.com/andikoseptaaditya-bit/perpustakaan-api
> **Video Tutorial (Google Drive):** https://drive.google.com/drive/folders/1nnIqQ7kpO90FT6q1zJuptGFLJA-xIzRs?usp=sharing

## Deskripsi

Aplikasi web dan REST API sederhana untuk mengelola koleksi perpustakaan (buku dan majalah). Pengguna dapat menambah koleksi, meminjam, mengembalikan (dengan perhitungan denda), dan menghapus. Dibuat dengan Python dan Flask, lalu dibungkus dengan Docker.

## Teknologi

Python, Flask, Gunicorn, HTML, CSS, JavaScript, JSON, unittest, Git/GitHub, Docker.

## Konsep yang Diterapkan

| Konsep | Lokasi |
|---|---|
| Variabel, operator, if-else, for, while | `app/dasar.py`, `app/services.py` |
| Struktur data (list, dictionary) | `app/services.py` |
| OOP: Encapsulation, Inheritance, Polymorphism | `app/models.py` |
| REST API dan JSON | `app/main.py` |
| Error handling (try-except, validasi, status code) | `app/main.py` |
| Antarmuka web | `app/static/index.html` |
| Unit test | `tests/test_api.py` |
| Containerization | `Dockerfile`, `docker-compose.yml` |

## Cara Menjalankan

### Dengan Python
```bash
pip install -r requirements.txt
python -m app.main
```
Buka http://localhost:5000 di browser.

### Dengan Docker
```bash
docker build -t perpustakaan-api .
docker run -p 5000:5000 perpustakaan-api
```
Buka http://localhost:5000 di browser.

## Endpoint API

| Method | Path | Fungsi |
|---|---|---|
| GET | `/` | Halaman web |
| GET | `/api/status` | Cek API hidup |
| GET | `/items` | Daftar item (`?tersedia=true` untuk yang tersedia saja) |
| GET | `/items/<id>` | Detail satu item |
| POST | `/items` | Tambah buku atau majalah |
| POST | `/items/<id>/pinjam` | Pinjam item |
| POST | `/items/<id>/kembali` | Kembalikan item dan hitung denda |
| DELETE | `/items/<id>` | Hapus item |
| GET | `/statistik` | Ringkasan koleksi |

## Penanganan Error

| Kondisi | Status |
|---|---|
| Input tidak valid (judul kosong, tahun bukan angka, body bukan JSON) | 400 |
| Item atau endpoint tidak ditemukan | 404 |
| Method tidak diizinkan | 405 |
| Pinjam item yang sedang dipinjam | 409 |
| Kesalahan tak terduga di server | 500 |

## Menjalankan Tes

```bash
python -m unittest discover -s tests -t . -v