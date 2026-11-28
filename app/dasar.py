TARIF_DENDA = 1000          # variabel + tipe data int

def hitung_denda(hari_terlambat):
    if hari_terlambat <= 0:                 # percabangan + operator perbandingan
        return 0
    return hari_terlambat * TARIF_DENDA     # operator aritmatika

def hitung_total_denda(daftar_hari):
    total = 0
    for hari in daftar_hari:                # perulangan for
        total += hitung_denda(hari)
    return total

def hitung_mundur(n):
    while n > 0:                            # perulangan while
        print(n)
        n -= 1

if __name__ == "__main__":
    print(hitung_denda(3))                  # 3000
    print(hitung_total_denda([0, 2, 5]))    # 7000