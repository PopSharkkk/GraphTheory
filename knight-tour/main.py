"""Entry point untuk program visualisasi The Knight's Tour (8x8)."""

from __future__ import annotations

import argparse

from solver import Position, format_square, parse_square, solve_knight_tour
from visualizer import animate_tour, plot_tour_with_graph


def _prompt_start_square() -> Position:
    """Prompt the user interactively for the starting square."""
    while True:
        raw = input("Mulai dari petak mana? (contoh: a1, d4, atau 0,0) [default: a1]: ").strip()
        if not raw:
            return parse_square("a1")
        try:
            return parse_square(raw)
        except ValueError as exc:
            print(f"Input tidak valid: {exc}")


def _prompt_tour_mode() -> str:
    """Prompt the user interactively to pick either open or closed tour."""
    while True:
        raw = input("Pilih jenis tour: (1) open / (2) closed [default: open]: ").strip().lower()
        if raw in ("", "1", "open"):
            return "open"
        if raw in ("2", "closed"):
            return "closed"
        print("Input tidak valid: pilih 'open' (1) atau 'closed' (2).")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Visualisasi Tugas Praktikum: The Knight's Tour (8x8)",
    )
    parser.add_argument(
        "--start",
        default=None,
        help="Kotak awal dalam notasi catur (mis. 'a1', 'd4') atau 'row,col' 0-indexed",
    )
    parser.add_argument(
        "--mode",
        choices=("open", "closed"),
        default=None,
        help="Jenis tour: 'open' atau 'closed'",
    )
    parser.add_argument(
        "--chessboard",
        action="store_true",
        help="Tampilkan warna kotak papan catur di belakang rute.",
    )
    parser.add_argument(
        "--numbers",
        action="store_true",
        help="Tampilkan nomor langkah (1-64) pada tiap kotak.",
    )
    parser.add_argument(
        "--animate",
        action="store_true",
        help="Jalankan animasi langkah demi langkah (untuk mode 'open' atau 'closed').",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=120,
        help="Kecepatan animasi dalam milidetik per langkah (default: 120).",
    )
    parser.add_argument(
        "--save",
        type=str,
        default=None,
        help="Simpan hasil visualisasi ke file gambar/animasi (mis. output.png atau tour.gif).",
    )
    parser.add_argument(
        "--no-show",
        action="store_true",
        help="Jangan tampilkan jendela GUI (berguna saat hanya menyimpan file).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    start = parse_square(args.start) if args.start is not None else _prompt_start_square()
    mode = args.mode if args.mode is not None else _prompt_tour_mode()
    show = not args.no_show

    is_closed = mode == "closed"
    tour = solve_knight_tour(start=start, closed=is_closed)
    if tour is None:
        raise RuntimeError(f"Gagal menemukan {mode} tour dari kotak {format_square(start)}.")

    if args.animate:
        animate_tour(
            tour,
            closed=is_closed,
            chessboard=args.chessboard,
            interval_ms=args.interval,
            save_path=args.save,
            show=show,
        )
    else:
        plot_tour_with_graph(
            tour,
            closed=is_closed,
            chessboard=args.chessboard,
            show_numbers=args.numbers,
            save_path=args.save,
            show=show,
        )


if __name__ == "__main__":
    main()
