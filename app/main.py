from flask import Flask, jsonify, request
from app.services import Perpustakaan

app = Flask(__name__)
perpus = Perpustakaan()


def error(pesan, kode):
    return jsonify({"error": pesan, "status": kode}), kode


def ambil_json():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ValueError("Body harus berupa JSON object yang valid")
    return data


def angka_bulat(nilai):
    return isinstance(nilai, int) and not isinstance(nilai, bool)


@app.get("/")
def beranda():
    return app.send_static_file("index.html")


@app.get("/api/status")
def status_api():
    return jsonify({"pesan": "API Perpustakaan Mini berjalan", "status": 200})


@app.get("/items")
def daftar_item():
    hanya = request.args.get("tersedia") == "true"
    return jsonify([i.to_dict() for i in perpus.semua(hanya)])


@app.get("/items/<int:id_item>")
def detail_item(id_item):
    try:
        return jsonify(perpus.cari(id_item).to_dict())
    except KeyError:
        return error(f"Item dengan id {id_item} tidak ditemukan", 404)


@app.post("/items")
def tambah_item():
    try:
        data = ambil_json()
        jenis = str(data.get("jenis", "")).strip().lower()
        judul = str(data.get("judul", "")).strip()
        tahun = data.get("tahun")

        if not judul:
            return error("Field 'judul' tidak boleh kosong", 400)
        if not angka_bulat(tahun) or not 1000 <= tahun <= 2100:
            return error("Field 'tahun' harus berupa angka bulat 1000-2100", 400)

        if jenis == "buku":
            penulis = str(data.get("penulis", "")).strip()
            if not penulis:
                return error("Field 'penulis' wajib untuk buku", 400)
            item = perpus.tambah("buku", judul, tahun, penulis=penulis)
        elif jenis == "majalah":
            edisi = str(data.get("edisi", "")).strip()
            if not edisi:
                return error("Field 'edisi' wajib untuk majalah", 400)
            item = perpus.tambah("majalah", judul, tahun, edisi=edisi)
        else:
            return error("Field 'jenis' harus 'buku' atau 'majalah'", 400)

        return jsonify(item.to_dict()), 201
    except ValueError as e:
        return error(str(e), 400)


@app.post("/items/<int:id_item>/pinjam")
def pinjam_item(id_item):
    try:
        item = perpus.cari(id_item)
        item.pinjam()
        return jsonify(item.to_dict())
    except KeyError:
        return error(f"Item dengan id {id_item} tidak ditemukan", 404)
    except ValueError as e:
        return error(str(e), 409)


@app.post("/items/<int:id_item>/kembali")
def kembali_item(id_item):
    try:
        item = perpus.cari(id_item)
        data = request.get_json(silent=True) or {}
        hari = data.get("hari_terlambat", 0)
        if not angka_bulat(hari) or hari < 0:
            return error("'hari_terlambat' harus bilangan bulat >= 0", 400)
        item.kembalikan()
        return jsonify({"item": item.to_dict(), "denda": item.hitung_denda(hari)})
    except KeyError:
        return error(f"Item dengan id {id_item} tidak ditemukan", 404)
    except ValueError as e:
        return error(str(e), 409)


@app.delete("/items/<int:id_item>")
def hapus_item(id_item):
    try:
        perpus.hapus(id_item)
        return jsonify({"pesan": f"Item {id_item} dihapus"})
    except KeyError:
        return error(f"Item dengan id {id_item} tidak ditemukan", 404)


@app.get("/statistik")
def statistik():
    return jsonify(perpus.statistik())


@app.errorhandler(404)
def not_found(_):
    return error("Endpoint tidak ditemukan", 404)


@app.errorhandler(405)
def method_not_allowed(_):
    return error("Method tidak diizinkan untuk endpoint ini", 405)


@app.errorhandler(Exception)
def server_error(e):
    return error("Terjadi kesalahan pada server", 500)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)