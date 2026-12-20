# ======================================================================
# PROYEK AKHIR STRUKTUR DATA - WARKOP WALIKOTA (KELOMPOK 7)
# ----------------------------------------------------------------------
# PEMBAGIAN MODUL (3 ANGGOTA):
#   Anggota 1 (Ria)   : Modul 1 - Circular Singly Linked List katalog menu
#                       + Modul 3 Bagian A - Stack Undo
#   Anggota 2 (Fadil) : Modul 2 - Queue Antrean Dapur
#                       + Modul 3 Bagian B - Doubly Linked List riwayat struk
#   Anggota 3 (Egi)   : Modul 4 - Bubble Sort (menu Z-A) +
#                       Selection Sort (omzet terbesar) + File I/O laporan
# ======================================================================


# ======================================================================
# MODUL 4 - ANGGOTA 3 (EGI): SORTING MANUAL
# ======================================================================
class EgiSorting:
    def egi_bubble_sort_nama_za(self, daftar):
        # daftar berisi [kode, nama, kategori, harga, stok]
        n = len(daftar)
        i = 0
        while i < n - 1:
            ada_tukar = False
            j = 0
            while j < n - 1 - i:
                # Z-A: tukar jika nama kiri lebih kecil dari nama kanan
                if daftar[j][1].lower() < daftar[j + 1][1].lower():
                    temp = daftar[j]
                    daftar[j] = daftar[j + 1]
                    daftar[j + 1] = temp
                    ada_tukar = True
                j += 1
            if ada_tukar is False:
                break
            i += 1


# ----------------------------------------------------------------------
# DEMO SEMENTARA (dihapus saat digabung dengan modul Ria dan Fadil)
# ----------------------------------------------------------------------
menu = [
    [104, "Kopi Susu Gula Aren", "Minuman", 15000, 10],
    [102, "Es Teh Tarik", "Minuman", 12000, 8],
    [107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5],
    [101, "Jalangkote (isi 3)", "Makanan", 10000, 12],
]
sorter = EgiSorting()
sorter.egi_bubble_sort_nama_za(menu)
print("=== MENU URUT NAMA Z-A (Bubble Sort) ===")
for m in menu:
    print(str(m[0]) + " | " + m[1])
