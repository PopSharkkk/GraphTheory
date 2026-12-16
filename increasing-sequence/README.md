# Increasing Sequence (LIS): Dynamic Programming dan Visualisasi Python

Program untuk menyelesaikan **Longest Increasing Subsequence**: dari array berukuran N, cari subsequence menaik terpanjang. Elemen boleh dilompati, tetapi urutannya tetap.

Program menampilkan panjang LIS dan **semua** sequence dengan panjang maksimum.

## Struktur Folder
- `incseq.cpp`: DP O(N²) dengan backtracking, mencetak semua jawaban.
- `visualisasi.py`: mengompilasi dan menjalankan `incseq.cpp`, lalu menggambar hasilnya dengan `matplotlib`.

## Cara Penyelesaian

1. `dp[i]` = panjang LIS yang berakhir di elemen ke-i. Nilai awalnya 1.
2. Untuk setiap `j < i` dengan `a[j] < a[i]`, hitung `dp[i] = max(dp[i], dp[j] + 1)`.
3. `prv[i]` menyimpan elemen sebelumnya. Semua kandidat dengan panjang sama disimpan.
4. Panjang LIS adalah nilai `dp` terbesar.
5. Telusuri `prv` mundur dari elemen dengan `dp` maksimum untuk mendapatkan sequence.

Contoh `1 3 2 5 4`:

| a[i]   | 1 | 3 | 2 | 5    | 4    |
|--------|---|---|---|------|------|
| dp[i]  | 1 | 2 | 2 | 3    | 3    |
| prv    | - | 1 | 1 | 3, 2 | 3, 2 |

Panjang LIS = 3, dengan jawaban `1 3 5`, `1 2 5`, `1 3 4`, dan `1 2 4`.

## Persiapan (Windows, MSYS2)

```powershell
C:\msys64\usr\bin\pacman.exe -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-python-matplotlib mingw-w64-ucrt-x86_64-tk
```

Pastikan `C:\msys64\ucrt64\bin` ada di PATH.

## Cara Menjalankan

Buka terminal di folder tempat file disimpan.

```powershell
# Program C++
g++ -std=c++17 incseq.cpp -o incseq
.\incseq

# Visualisasi (kompilasi C++ dilakukan otomatis)
python visualisasi.py
```

### Format Masukan

Untuk program C++, masukkan N lalu elemennya:

```
6
2 1 4 3 6 5
```

Untuk `visualisasi.py`, cukup masukkan elemennya:

```
2 1 4 3 6 5
```

### Contoh Keluaran

```
Panjang: 3
1: 2 4 6
2: 1 4 6
3: 2 3 6
4: 1 3 6
5: 2 4 5
6: 1 4 5
7: 2 3 5
8: 1 3 5
```

Visualisasi juga disimpan sebagai `lis.png`.

## Catatan
- Angka kembar dapat membuat sequence yang sama tercetak lebih dari sekali. Visualisasi hanya menggambar yang unik, maksimal 12.
- Jumlah jawaban dapat tumbuh secara eksponensial. `visualisasi.py` menghentikan proses C++ setelah 10 detik.