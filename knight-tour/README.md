# The Knight's Tour (8 x 8): Visualisasi Python

Program Python untuk menyelesaikan dan memvisualisasikan **Tugas Praktikum: The Knight's Tour** pada papan catur **8 x 8** dari sebarang kotak awal, untuk dua kondisi:
1. **Open Tour**: kuda mengunjungi semua 64 kotak dan berakhir di sebarang kotak.
2. **Closed Tour**: kuda mengunjungi semua 64 kotak dan berakhir di *attacking square* (kotak ke-64 dapat melangkah kembali ke kotak awal).

## Struktur Folder
- `solver.py`: Algoritma Warnsdorff's heuristic dengan tie-breaking dan backtracking terbatas untuk mencari Open Tour maupun Closed Tour.
- `visualizer.py`: Visualisasi rute perjalanan menggunakan `matplotlib` (diagram rute seperti pada referensi tugas, perbandingan Open vs Closed, serta animasi langkah demi langkah).
- `main.py`: CLI untuk menjalankan solver dan visualisasi.
- `test_knight_tour.py`: Unit test untuk memverifikasi seluruh 64 kotak awal (Open & Closed Tour).

## Cara Menjalankan

```bash
cd knight-tour

# Jalankan program (menanyakan petak awal dan pilihan open/closed, lalu membuka GUI papan + Knight's Graph DFS)
python3 main.py

# Pilih petak awal dan mode langsung dari CLI
python3 main.py --start d4 --mode closed

# Tampilkan dengan nomor langkah (1-64) dan warna papan catur
python3 main.py --start a1 --mode open --numbers --chessboard

# Jalankan animasi langkah demi langkah
python3 main.py --start e4 --mode closed --animate --chessboard

# Simpan hasil visualisasi ke file PNG tanpa membuka jendela GUI
python3 main.py --start a1 --mode closed --save knight_tour.png --no-show
```

## Menjalankan Unit Test

```bash
cd knight-tour
python3 -m unittest test_knight_tour.py -v
```
