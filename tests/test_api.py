import unittest
from app import main
from app.services import Perpustakaan
from app.models import Buku, Majalah


class TestOOP(unittest.TestCase):
    def test_polymorphism_denda(self):
        b = Buku(1, "A", 2020, "X")
        m = Majalah(2, "B", 2021, "Edisi 1")
        self.assertEqual(b.hitung_denda(3), 3000)
        self.assertEqual(m.hitung_denda(3), 1500)

    def test_encapsulation(self):
        b = Buku(1, "A", 2020, "X")
        with self.assertRaises(AttributeError):
            b.judul = "Ubah"


class TestAPI(unittest.TestCase):
    def setUp(self):
        main.perpus = Perpustakaan()          # data bersih sebelum tiap tes
        self.c = main.app.test_client() 
        
    def test_halaman_web(self):
        r = self.c.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn("Perpustakaan Mini", r.get_data(as_text=True))

    def test_status_api(self):
        r = self.c.get("/api/status")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["status"], 200) 

    def test_tambah_dan_list(self):
        r = self.c.post("/items", json={"jenis": "buku", "judul": "Python",
                                        "tahun": 2024, "penulis": "Budi"})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(len(self.c.get("/items").get_json()), 1)

    def test_judul_kosong_400(self):
        r = self.c.post("/items", json={"jenis": "buku", "judul": "",
                                        "tahun": 2024, "penulis": "A"})
        self.assertEqual(r.status_code, 400)

    def test_tahun_salah_tipe_400(self):
        r = self.c.post("/items", json={"jenis": "buku", "judul": "X",
                                        "tahun": "abc", "penulis": "A"})
        self.assertEqual(r.status_code, 400)

    def test_body_bukan_json_400(self):
        r = self.c.post("/items", data="bukan json", content_type="text/plain")
        self.assertEqual(r.status_code, 400)

    def test_tidak_ditemukan_404(self):
        self.assertEqual(self.c.get("/items/99").status_code, 404)

    def test_pinjam_dua_kali_409(self):
        self.c.post("/items", json={"jenis": "majalah", "judul": "M",
                                    "tahun": 2023, "edisi": "5"})
        self.assertEqual(self.c.post("/items/1/pinjam").status_code, 200)
        self.assertEqual(self.c.post("/items/1/pinjam").status_code, 409)

    def test_kembali_dengan_denda(self):
        self.c.post("/items", json={"jenis": "buku", "judul": "B",
                                    "tahun": 2022, "penulis": "P"})
        self.c.post("/items/1/pinjam")
        r = self.c.post("/items/1/kembali", json={"hari_terlambat": 2})
        self.assertEqual(r.get_json()["denda"], 2000)

    def test_statistik(self):
        self.c.post("/items", json={"jenis": "buku", "judul": "B",
                                    "tahun": 2022, "penulis": "P"})
        self.c.post("/items/1/pinjam")
        self.assertEqual(self.c.get("/statistik").get_json(),
                         {"total": 1, "dipinjam": 1, "tersedia": 0})


if __name__ == "__main__":
    unittest.main()