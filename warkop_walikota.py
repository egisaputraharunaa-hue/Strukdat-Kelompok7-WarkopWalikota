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
# MODUL 1 - ANGGOTA 1 (RIA): CIRCULAR SINGLY LINKED LIST KATALOG MENU
# ======================================================================
def ria_format_rupiah(angka):
    teks = str(angka)
    hasil = ""
    hitung = 0
    i = len(teks) - 1
    while i >= 0:
        if hitung == 3:
            hasil = "." + hasil
            hitung = 0
        hasil = teks[i] + hasil
        hitung += 1
        i -= 1
    return "Rp " + hasil


def ria_baca_angka(pesan):
    # Membaca angka dari input; mengembalikan -1 jika input tidak valid
    teks = input(pesan).strip()
    if teks.isdigit():
        return int(teks)
    return -1


class RiaMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None  # pointer ke node berikutnya


class RiaMenuCircularLinkedList:
    def __init__(self):
        self.head = None

    def ria_tambah_menu(self, kode, nama, kategori, harga, stok):
        # Tambah node di belakang; next node terakhir menunjuk kembali ke head
        baru = RiaMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = baru
            baru.next = baru
            return
        cur = self.head
        while cur.next is not self.head:
            cur = cur.next
        cur.next = baru
        baru.next = self.head

    def ria_count_nodes(self):
        # Menghitung jumlah node aktif
        if self.head is None:
            return 0
        jumlah = 1
        cur = self.head.next
        while cur is not self.head:
            jumlah += 1
            cur = cur.next
        return jumlah

    def ria_cari_menu(self, kode):
        # Pencarian node berdasarkan kode menu
        if self.head is None:
            return None
        cur = self.head
        while True:
            if cur.kode == kode:
                return cur
            cur = cur.next
            if cur is self.head:
                return None

    def ria_cari_termahal(self):
        # Mencari node dengan harga tertinggi
        if self.head is None:
            return None
        termahal = self.head
        cur = self.head.next
        while cur is not self.head:
            if cur.harga > termahal.harga:
                termahal = cur
            cur = cur.next
        return termahal

    def ria_kurangi_stok(self, kode, jumlah):
        # Pengurangan stok real-time. True jika berhasil.
        node = self.ria_cari_menu(kode)
        if node is None or node.stok < jumlah:
            return False
        node.stok -= jumlah
        return True

    def ria_kembalikan_stok(self, kode, jumlah):
        node = self.ria_cari_menu(kode)
        if node is not None:
            node.stok += jumlah

    def ria_tampilkan_katalog(self):
        print("\n=== KATALOG MENU WARKOP WALIKOTA ===")
        print("Kode | Nama Menu               | Kategori | Harga       | Stok")
        if self.head is None:
            print("(menu kosong)")
            return
        cur = self.head
        while True:
            print(str(cur.kode) + "  | " + cur.nama.ljust(23) + " | " +
                  cur.kategori.ljust(8) + " | " +
                  ria_format_rupiah(cur.harga).ljust(11) + " | " +
                  str(cur.stok) + " porsi")
            cur = cur.next
            if cur is self.head:
                break


# ======================================================================
# MODUL 4 - ANGGOTA 3 (EGI): SORTING MANUAL + LAPORAN FILE I/O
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

    def egi_selection_sort_omzet(self, daftar):
        # daftar berisi [no_struk, total, ringkasan]; urut total terbesar
        n = len(daftar)
        i = 0
        while i < n - 1:
            idx_maks = i
            j = i + 1
            while j < n:
                if daftar[j][1] > daftar[idx_maks][1]:
                    idx_maks = j
                j += 1
            if idx_maks != i:
                temp = daftar[i]
                daftar[i] = daftar[idx_maks]
                daftar[idx_maks] = temp
            i += 1

    def egi_simpan_laporan(self, transaksi):
        # Urutkan omzet terbesar, lalu tulis ke file laporan
        self.egi_selection_sort_omzet(transaksi)
        total_omzet = 0
        for t in transaksi:
            total_omzet += t[1]

        file = open("laporan_warkop_walikota.txt", "w")
        file.write("LAPORAN WARKOP WALIKOTA - OMZET TERBESAR\n")
        file.write("=========================================\n")
        urut = 1
        for t in transaksi:
            file.write(str(urut) + ". Struk #" + str(t[0]) + " | Rp " +
                       str(t[1]) + " | " + t[2] + "\n")
            urut += 1
        file.write("-----------------------------------------\n")
        file.write("Jumlah transaksi : " + str(len(transaksi)) + "\n")
        file.write("TOTAL OMZET      : Rp " + str(total_omzet) + "\n")
        file.close()



# ----------------------------------------------------------------------
# DEMO SEMENTARA (dihapus saat digabung dengan modul Fadil)
# ----------------------------------------------------------------------
menu = RiaMenuCircularLinkedList()
menu.ria_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
menu.ria_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
menu.ria_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
menu.ria_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
menu.ria_tampilkan_katalog()
print("Jumlah node menu aktif: " + str(menu.ria_count_nodes()))
termahal = menu.ria_cari_termahal()
print("Menu termahal: " + termahal.nama + " (" + ria_format_rupiah(termahal.harga) + ")")
