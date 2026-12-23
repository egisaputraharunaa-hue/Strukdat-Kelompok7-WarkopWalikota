# ======================================================================
# PROYEK AKHIR STRUKTUR DATA - WARKOP WALIKOTA (KELOMPOK 7)
# ----------------------------------------------------------------------
# PEMBAGIAN MODUL (3 ANGGOTA):
#   Anggota 1 (Ria)   : Modul 1 - Circular Singly Linked List (katalog
#                       menu & stok, count_nodes, cari termahal)
#                       + Modul 3 Bagian A - Stack (Undo item)
#   Anggota 2 (Fadil) : Modul 2 - Queue Antrean Dapur (pesanan Makanan
#                       diproses setelah pesanan Minuman)
#                       + Modul 3 Bagian B - Doubly Linked List (riwayat struk)
#   Anggota 3 (Egi)   : Modul 4 - Bubble Sort (menu Nama Z-A) +
#                       Selection Sort (laporan Omzet Terbesar) + File I/O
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
# MODUL 3 BAGIAN A - ANGGOTA 1 (RIA): STACK UNDO ITEM
# ======================================================================
class RiaItemNode:
    def __init__(self, kode, nama, kategori, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.next = None  # pointer ke item di bawahnya


class RiaUndoStack:
    def __init__(self):
        self.top = None
        self.ukuran = 0

    def ria_kosong(self):
        return self.top is None

    def ria_push(self, kode, nama, kategori, harga, jumlah):
        baru = RiaItemNode(kode, nama, kategori, harga, jumlah)
        baru.next = self.top  # node baru menunjuk top lama
        self.top = baru       # top pindah ke node baru
        self.ukuran += 1

    def ria_pop(self):
        if self.top is None:
            return None
        node = self.top
        self.top = self.top.next  # top turun satu node
        node.next = None
        self.ukuran -= 1
        return node

    def ria_peek(self):
        return self.top

    def ria_total(self):
        total = 0
        cur = self.top
        while cur is not None:
            total += cur.harga * cur.jumlah
            cur = cur.next
        return total

    def ria_ada_minuman(self):
        cur = self.top
        while cur is not None:
            if cur.kategori == "Minuman":
                return True
            cur = cur.next
        return False

    def ria_ringkasan(self):
        # Teks ringkasan item berurutan dari yang pertama diinput
        teks = ""
        cur = self.top
        while cur is not None:
            bagian = str(cur.jumlah) + "x " + cur.nama
            if teks == "":
                teks = bagian
            else:
                teks = bagian + ", " + teks
            cur = cur.next
        return teks

    def ria_kosongkan(self):
        self.top = None
        self.ukuran = 0

    def ria_tampilkan_keranjang(self):
        print("\n--- KERANJANG (item terbaru di atas) ---")
        if self.top is None:
            print("(kosong)")
            return
        cur = self.top
        while cur is not None:
            print(str(cur.jumlah) + "x " + cur.nama + " = " +
                  ria_format_rupiah(cur.harga * cur.jumlah))
            cur = cur.next
        print("TOTAL: " + ria_format_rupiah(self.ria_total()))


# ======================================================================
# MODUL 2 - ANGGOTA 2 (FADIL): QUEUE ANTREAN DAPUR
# Aturan Kelompok 7: pesanan yang SELURUH itemnya Makanan diproses
# setelah pesanan Minuman selesai.
# ======================================================================
class FadilPesananNode:
    def __init__(self, no_pesanan, ringkasan, total, ada_minuman):
        self.no_pesanan = no_pesanan
        self.ringkasan = ringkasan
        self.total = total
        self.ada_minuman = ada_minuman  # False = seluruh item Makanan
        self.next = None


class FadilAntreanDapur:
    def __init__(self):
        self.head = None  # depan antrean (keluar)
        self.tail = None  # belakang antrean (masuk)

    def fadil_kosong(self):
        return self.head is None

    def fadil_enqueue(self, node):
        if self.head is None:
            self.head = node
            self.tail = node
            return
        if node.ada_minuman is False:
            # Pesanan makanan murni: masuk paling belakang
            self.tail.next = node
            self.tail = node
            return
        # Pesanan yang memuat Minuman: sisipkan setelah pesanan Minuman
        # terakhir (di depan semua pesanan makanan murni)
        terakhir_minuman = None
        cur = self.head
        while cur is not None:
            if cur.ada_minuman is True:
                terakhir_minuman = cur
            cur = cur.next
        if terakhir_minuman is None:
            node.next = self.head
            self.head = node
        else:
            node.next = terakhir_minuman.next
            terakhir_minuman.next = node
            if terakhir_minuman is self.tail:
                self.tail = node

    def fadil_dequeue(self):
        if self.head is None:
            return None
        node = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        node.next = None
        return node

    def fadil_peek(self):
        return self.head

    def fadil_tampilkan_antrean(self):
        print("\n=== ANTREAN DAPUR (depan -> belakang) ===")
        if self.head is None:
            print("(antrean kosong)")
            return
        cur = self.head
        urut = 1
        while cur is not None:
            jenis = "Ada Minuman" if cur.ada_minuman else "Makanan saja"
            print(str(urut) + ". Pesanan #" + str(cur.no_pesanan) + " [" +
                  jenis + "] " + cur.ringkasan + " | " +
                  ria_format_rupiah(cur.total))
            cur = cur.next
            urut += 1


# ======================================================================
# MODUL 3 BAGIAN B - ANGGOTA 2 (FADIL): DOUBLY LINKED LIST RIWAYAT STRUK
# ======================================================================
class FadilStrukNode:
    def __init__(self, no_struk, ringkasan, total):
        self.no_struk = no_struk
        self.ringkasan = ringkasan
        self.total = total
        self.prev = None
        self.next = None


class FadilRiwayatStrukDLL:
    def __init__(self):
        self.head = None
        self.tail = None
        self.kursor = None  # struk yang sedang dilihat

    def fadil_tambah_struk(self, no_struk, ringkasan, total):
        baru = FadilStrukNode(no_struk, ringkasan, total)
        if self.head is None:
            self.head = baru
            self.tail = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
            self.tail = baru
        self.kursor = self.tail

    def fadil_tampilkan_kursor(self):
        if self.kursor is None:
            print("(belum ada riwayat struk)")
            return
        print("\n--- STRUK #" + str(self.kursor.no_struk) + " ---")
        print("Item  : " + self.kursor.ringkasan)
        print("Total : " + ria_format_rupiah(self.kursor.total))

    def fadil_mundur(self):
        if self.kursor is None:
            print("(belum ada riwayat struk)")
        elif self.kursor.prev is None:
            print("Sudah di struk paling awal.")
        else:
            self.kursor = self.kursor.prev
        self.fadil_tampilkan_kursor()

    def fadil_maju(self):
        if self.kursor is None:
            print("(belum ada riwayat struk)")
        elif self.kursor.next is None:
            print("Sudah di struk paling akhir.")
        else:
            self.kursor = self.kursor.next
        self.fadil_tampilkan_kursor()


# ======================================================================
# MODUL 4 - ANGGOTA 3 (EGI): SORTING MANUAL + LAPORAN FILE I/O
# Bubble Sort  : menu urut Nama Z-A
# Selection Sort: transaksi urut Omzet Terbesar
# ======================================================================
class EgiSorting:
    def egi_ambil_menu(self, menu):
        # Salin isi Circular Linked List menjadi list sementara untuk disorting
        hasil = []
        if menu.head is None:
            return hasil
        cur = menu.head
        while True:
            hasil.append([cur.kode, cur.nama, cur.kategori, cur.harga, cur.stok])
            cur = cur.next
            if cur is menu.head:
                break
        return hasil

    def egi_bubble_sort_nama_za(self, daftar):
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

    def egi_tampilkan_menu_za(self, menu):
        daftar = self.egi_ambil_menu(menu)
        self.egi_bubble_sort_nama_za(daftar)
        print("\n=== MENU URUT NAMA Z-A (Bubble Sort) ===")
        for m in daftar:
            print(str(m[0]) + " | " + m[1].ljust(23) + " | " +
                  ria_format_rupiah(m[3]) + " | stok " + str(m[4]))

    def egi_tutup_kasir(self, riwayat):
        # Kumpulkan transaksi dari DLL, urutkan, simpan ke file
        transaksi = []
        cur = riwayat.head
        while cur is not None:
            transaksi.append([cur.no_struk, cur.total, cur.ringkasan])
            cur = cur.next
        self.egi_selection_sort_omzet(transaksi)

        total_omzet = 0
        for t in transaksi:
            total_omzet += t[1]

        file = open("laporan_warkop_walikota.txt", "w")
        file.write("LAPORAN WARKOP WALIKOTA - OMZET TERBESAR\n")
        file.write("=========================================\n")
        urut = 1
        for t in transaksi:
            file.write(str(urut) + ". Struk #" + str(t[0]) + " | " +
                       ria_format_rupiah(t[1]) + " | " + t[2] + "\n")
            urut += 1
        file.write("-----------------------------------------\n")
        file.write("Jumlah transaksi : " + str(len(transaksi)) + "\n")
        file.write("TOTAL OMZET      : " + ria_format_rupiah(total_omzet) + "\n")
        file.close()

        print("\n=== REKAP OMZET TERBESAR ===")
        urut = 1
        for t in transaksi:
            print(str(urut) + ". Struk #" + str(t[0]) + " | " +
                  ria_format_rupiah(t[1]))
            urut += 1
        print("TOTAL OMZET: " + ria_format_rupiah(total_omzet))
        print("Laporan disimpan ke laporan_warkop_walikota.txt")


# ======================================================================
# PROGRAM UTAMA (KASIR CLI)
# ======================================================================
def ria_jalankan_kasir():
    menu = RiaMenuCircularLinkedList()
    menu.ria_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    menu.ria_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    menu.ria_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    menu.ria_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    keranjang = RiaUndoStack()
    antrean = FadilAntreanDapur()
    riwayat = FadilRiwayatStrukDLL()
    sorter = EgiSorting()
    nomor_pesanan = 1

    while True:
        print("\n========== KASIR WARKOP WALIKOTA ==========")
        print("1. Lihat katalog menu")
        print("2. Tambah item ke keranjang")
        print("3. Undo item terakhir")
        print("4. Lihat keranjang")
        print("5. Bayar (checkout)")
        print("6. Lihat antrean dapur")
        print("7. Proses pesanan dapur (dequeue)")
        print("8. Riwayat struk (maju/mundur)")
        print("9. Menu urut Nama Z-A")
        print("10. Info menu (jumlah node & termahal)")
        print("0. TUTUP KASIR")
        pilih = ria_baca_angka("Pilih: ")

        if pilih == 1:
            menu.ria_tampilkan_katalog()

        elif pilih == 2:
            menu.ria_tampilkan_katalog()
            kode = ria_baca_angka("Kode menu: ")
            node = menu.ria_cari_menu(kode)
            if node is None:
                print("Kode menu tidak ditemukan.")
                continue
            jumlah = ria_baca_angka("Jumlah porsi: ")
            if jumlah <= 0:
                print("Jumlah tidak valid.")
            elif menu.ria_kurangi_stok(kode, jumlah):
                keranjang.ria_push(node.kode, node.nama, node.kategori,
                                   node.harga, jumlah)
                print("Ditambahkan: " + str(jumlah) + "x " + node.nama)
            else:
                print("Stok tidak cukup (sisa " + str(node.stok) + ").")

        elif pilih == 3:
            item = keranjang.ria_pop()
            if item is None:
                print("Keranjang kosong, tidak ada yang di-undo.")
            else:
                menu.ria_kembalikan_stok(item.kode, item.jumlah)
                print("Undo: " + str(item.jumlah) + "x " + item.nama +
                      " dibatalkan, stok dikembalikan.")

        elif pilih == 4:
            keranjang.ria_tampilkan_keranjang()

        elif pilih == 5:
            if keranjang.ria_kosong():
                print("Keranjang kosong.")
                continue
            total = keranjang.ria_total()
            keranjang.ria_tampilkan_keranjang()
            bayar = ria_baca_angka("Uang bayar: ")
            if bayar < total:
                print("Uang kurang. Pembayaran dibatalkan (keranjang tetap).")
                continue
            ringkasan = keranjang.ria_ringkasan()
            pesanan = FadilPesananNode(nomor_pesanan, ringkasan, total,
                                       keranjang.ria_ada_minuman())
            antrean.fadil_enqueue(pesanan)
            riwayat.fadil_tambah_struk(nomor_pesanan, ringkasan, total)
            print("LUNAS. Kembalian: " + ria_format_rupiah(bayar - total))
            print("Pesanan #" + str(nomor_pesanan) + " masuk antrean dapur.")
            nomor_pesanan += 1
            keranjang.ria_kosongkan()

        elif pilih == 6:
            antrean.fadil_tampilkan_antrean()

        elif pilih == 7:
            selesai = antrean.fadil_dequeue()
            if selesai is None:
                print("Antrean dapur kosong.")
            else:
                print("Pesanan #" + str(selesai.no_pesanan) +
                      " selesai diproses: " + selesai.ringkasan)

        elif pilih == 8:
            riwayat.fadil_tampilkan_kursor()
            sub = input("[M]undur / [N] maju / lainnya kembali: ").strip().lower()
            while sub == "m" or sub == "n":
                if sub == "m":
                    riwayat.fadil_mundur()
                else:
                    riwayat.fadil_maju()
                sub = input("[M]undur / [N] maju / lainnya kembali: ").strip().lower()

        elif pilih == 9:
            sorter.egi_tampilkan_menu_za(menu)

        elif pilih == 10:
            print("Jumlah node menu aktif: " + str(menu.ria_count_nodes()))
            t = menu.ria_cari_termahal()
            if t is not None:
                print("Menu termahal: " + t.nama + " (" +
                      ria_format_rupiah(t.harga) + ")")

        elif pilih == 0:
            sorter.egi_tutup_kasir(riwayat)
            print("Kasir ditutup. Sampai jumpa!")
            break

        else:
            print("Pilihan tidak valid.")


ria_jalankan_kasir()
