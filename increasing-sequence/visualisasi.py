import math
import subprocess
import sys
from pathlib import Path
import matplotlib.pyplot as plt

FOLDER = Path(__file__).resolve().parent
SUMBER = FOLDER / "incseq.cpp"
PROGRAM = FOLDER / ("incseq.exe" if sys.platform == "win32" else "lis_semua")
MAKS_GRAFIK = 12


def cari_posisi(a, seq):
    """Cari indeks tiap nilai LIS di array asli."""
    posisi, i = [], 0
    for x in seq:
        while a[i] != x:
            i += 1
        posisi.append(i)
        i += 1
    return posisi


def main():
    a = [int(x) for x in input("Masukkan array (pisahkan spasi): ").split()]
    if not a:
        sys.exit("Array kosong.")

    subprocess.run(["g++", "-std=c++17", str(SUMBER), "-o", str(PROGRAM)], check=True)
    masukan = f"{len(a)}\n{' '.join(map(str, a))}\n"
    keluaran = subprocess.run([str(PROGRAM)], input=masukan, capture_output=True,
                              text=True, check=True, timeout=10).stdout
    print(keluaran)

    # baris jawaban berbentuk "1: 2 4 6"; nilai kembar cukup digambar sekali
    semua = [tuple(map(int, b.split(":")[1].split()))
             for b in keluaran.splitlines()[1:]]
    unik = list(dict.fromkeys(semua))
    tampil = unik[:MAKS_GRAFIK]

    kolom = min(4, len(tampil))
    baris = math.ceil(len(tampil) / kolom)
    fig, sumbu = plt.subplots(baris, kolom, figsize=(4 * kolom, 3 * baris), squeeze=False)

    for ax in sumbu.flat:
        ax.axis("off")
    for no, (ax, seq) in enumerate(zip(sumbu.flat, tampil), 1):
        pos = cari_posisi(a, seq)
        ax.axis("on")
        warna = ["orange" if i in pos else "lightgray" for i in range(len(a))]
        ax.bar(range(len(a)), a, color=warna)
        ax.plot(pos, seq, "o-", color="red")
        ax.set_xticks(range(len(a)), a)
        ax.set_title(f"Jawaban {no}: {list(seq)}")

    fig.suptitle(f"Panjang LIS = {len(unik[0])}, jawaban unik = {len(unik)}")
    fig.tight_layout()
    fig.savefig(FOLDER / "lis.png", dpi=110)
    plt.show()


if __name__ == "__main__":
    main()