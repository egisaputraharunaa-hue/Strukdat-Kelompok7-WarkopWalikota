# Strukdat-Kelompok7-WarkopWalikota

Proyek Akhir Mata Kuliah **Struktur Data (Python)** — Kelompok 7.

Sistem kasir dan manajemen antrean dapur berbasis terminal (CLI) untuk **Warkop Walikota**,
dibangun dari nol dengan Python OOP (class dan Node) tanpa struktur data instan bawaan Python.

## Anggota dan Pembagian Tugas

| Anggota | Peran | Modul yang Dikerjakan |
|---|---|---|
| Egi Saputra | Ketua, Anggota 3 (Analitik & Laporan) | Modul 4: Bubble Sort (menu Nama Z–A), Selection Sort (laporan Omzet Terbesar), penyimpanan laporan ke file `.txt` |
| Ria Ananta | Anggota 1 (Katalog & Undo) | Modul 1: Circular Singly Linked List katalog menu dan stok; Modul 3 Bagian A: Stack fitur Undo |
| Ahmad Fadil Muharamain | Anggota 2 (Dapur & Riwayat Struk) | Modul 2: Queue antrean dapur; Modul 3 Bagian B: Doubly Linked List riwayat struk |

Setiap class dan method diawali nama panggilan pembuatnya (`ria`, `fadil`, `egi`).

## Spesifikasi Kelompok 7

| Komponen | Varian yang Diterapkan |
|---|---|
| Linked List Menu (Modul 1) | Circular Singly Linked List, dengan `ria_count_nodes()` dan pencarian menu termahal |
| Antrean Dapur (Modul 2) | Pesanan yang seluruh itemnya Makanan diproses setelah pesanan Minuman |
| Sorting (Modul 4) | Bubble Sort (menu urut Nama Z–A) dan Selection Sort (laporan Omzet Terbesar) |

## Fitur Program

- Katalog menu dan stok real-time (pengurangan stok saat pesanan ditambahkan)
- Keranjang pesanan dengan fitur Undo item terakhir (Stack)
- Antrean dapur (Queue) dengan aturan prioritas Kelompok 7
- Riwayat struk lunas dengan navigasi maju/mundur (Doubly Linked List)
- Tampilan menu urut Nama Z–A (Bubble Sort)
- Tutup kasir: rekap omzet terbesar (Selection Sort) disimpan ke `laporan_warkop_walikota.txt`

## Data Menu Awal

| Kode | Nama Menu | Kategori | Harga | Stok |
|---|---|---|---|---|
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 |

## Cara Menjalankan

```
python warkop_walikota.py
```

Program berjalan di terminal dan hanya membutuhkan Python (tanpa library tambahan).

## Batasan Teknis yang Dipatuhi

- Tanpa `import`
- Tanpa `list.sort()` dan `sorted()`
- Tanpa `dict`, `set`, `collections.deque`, `queue.Queue`, dan `list.pop(0)`
- Seluruh struktur data (Linked List, Stack, Queue, DLL) dan algoritma sorting ditulis manual
