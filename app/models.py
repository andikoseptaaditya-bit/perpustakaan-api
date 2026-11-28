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