from app.models import Buku, Majalah


class Perpustakaan:
    def __init__(self):
        self._koleksi = {}      # dictionary: id -> object
        self._berikutnya = 1    # penghitung id otomatis

    def tambah(self, jenis, judul, tahun, **extra):
        if jenis == "buku":                                   # percabangan
            item = Buku(self._berikutnya, judul, tahun, extra["penulis"])
        elif jenis == "majalah":
            item = Majalah(self._berikutnya, judul, tahun, extra["edisi"])
        else:
            raise ValueError("Jenis harus 'buku' atau 'majalah'")
        self._koleksi[item.id] = item
        self._berikutnya += 1
        return item

    def semua(self, hanya_tersedia=False):
        hasil = []                                            # list
        for item in self._koleksi.values():                   # perulangan for
            if hanya_tersedia and not item.tersedia:          # operator logika
                continue
            hasil.append(item)
        return hasil

    def cari(self, id_item):
        if id_item not in self._koleksi:
            raise KeyError(id_item)
        return self._koleksi[id_item]

    def hapus(self, id_item):
        self.cari(id_item)              # memastikan ada, kalau tidak: KeyError
        del self._koleksi[id_item]

    def statistik(self):
        total = len(self._koleksi)
        dipinjam = 0
        i = 0
        daftar = list(self._koleksi.values())
        while i < total:                                      # perulangan while
            if not daftar[i].tersedia:
                dipinjam += 1
            i += 1
        return {"total": total, "dipinjam": dipinjam, "tersedia": total - dipinjam}