from flask import Flask, jsonify, request
from app.services import Perpustakaan

app = Flask(__name__)
perpus = Perpustakaan()


@app.get("/")
def beranda():
    return jsonify({"pesan": "API Perpustakaan Mini berjalan"})


@app.get("/items")
def daftar_item():
    return jsonify([i.to_dict() for i in perpus.semua()])


@app.post("/items")
def tambah_item():
    data = request.get_json()
    if data["jenis"] == "buku":
        item = perpus.tambah("buku", data["judul"], data["tahun"], penulis=data["penulis"])
    else:
        item = perpus.tambah("majalah", data["judul"], data["tahun"], edisi=data["edisi"])
    return jsonify(item.to_dict()), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)