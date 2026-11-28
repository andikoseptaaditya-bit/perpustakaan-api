class ItemPerpustakaan:
    TARIF_DENDA_PER_HARI = 1000

    def __init__(self, id_item, judul, tahun):
        self.__id = id_item            # dua underscore = private
        self.__judul = judul
        self.__tahun = tahun
        self.__tersedia = True

    # --- Getter: hanya bisa dibaca ---
    @property
    def id(self):
        return self.__id

    @property
    def judul(self):
        return self.__judul

    @property
    def tahun(self):
        return self.__tahun

    @property
    def tersedia(self):
        return self.__tersedia

    # --- Method yang boleh mengubah status, dengan aturan ---
    def pinjam(self):
        if not self.__tersedia:
            raise ValueError("Item sedang dipinjam")
        self.__tersedia = False

    def kembalikan(self):
        if self.__tersedia:
            raise ValueError("Item tidak sedang dipinjam")
        self.__tersedia = True

    def hitung_denda(self, hari_terlambat):
        return max(hari_terlambat, 0) * self.TARIF_DENDA_PER_HARI

    def jenis(self):
        return "item"

    def to_dict(self):
        return {
            "id": self.__id,
            "jenis": self.jenis(),
            "judul": self.__judul,
            "tahun": self.__tahun,
            "tersedia": self.__tersedia,
        }

class Buku(ItemPerpustakaan):               # INHERITANCE
    def __init__(self, id_item, judul, tahun, penulis):
        super().__init__(id_item, judul, tahun)   # panggil constructor induk
        self.__penulis = penulis

    @property
    def penulis(self):
        return self.__penulis

    def jenis(self):                        # override
        return "buku"

    def to_dict(self):
        data = super().to_dict()
        data["penulis"] = self.__penulis
        return data


class Majalah(ItemPerpustakaan):
    def __init__(self, id_item, judul, tahun, edisi):
        super().__init__(id_item, judul, tahun)
        self.__edisi = edisi

    @property
    def edisi(self):
        return self.__edisi

    def jenis(self):
        return "majalah"

    def hitung_denda(self, hari_terlambat): # POLYMORPHISM: override
        return max(hari_terlambat, 0) * 500

    def to_dict(self):
        data = super().to_dict()
        data["edisi"] = self.__edisi
        return data