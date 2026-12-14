"""Unit tests for the 8x8 Knight's Tour solver (Open & Closed)."""

import unittest

from solver import format_square, is_valid_move, parse_square, solve_knight_tour


class TestKnightTour(unittest.TestCase):
    def test_parse_and_format_square(self) -> None:
        self.assertEqual(parse_square("a1"), (0, 0))
        self.assertEqual(parse_square("h8"), (7, 7))
        self.assertEqual(parse_square("3,4"), (3, 4))
        self.assertEqual(format_square((0, 0)), "a1")
        self.assertEqual(format_square((7, 7)), "h8")

    def test_all_starting_squares_open_tour(self) -> None:
        for r in range(8):
            for c in range(8):
                tour = solve_knight_tour((r, c), closed=False)
                self.assertIsNotNone(tour, f"Open tour gagal dari {(r, c)}")
                assert tour is not None
                self.assertEqual(len(tour), 64)
                self.assertEqual(len(set(tour)), 64)
                self.assertEqual(tour[0], (r, c))
                for i in range(63):
                    self.assertTrue(is_valid_move(tour[i], tour[i + 1]))

    def test_all_starting_squares_closed_tour(self) -> None:
        for r in range(8):
            for c in range(8):
                tour = solve_knight_tour((r, c), closed=True)
                self.assertIsNotNone(tour, f"Closed tour gagal dari {(r, c)}")
                assert tour is not None
                self.assertEqual(len(tour), 64)
                self.assertEqual(len(set(tour)), 64)
                self.assertEqual(tour[0], (r, c))
                for i in range(63):
                    self.assertTrue(is_valid_move(tour[i], tour[i + 1]))
                self.assertTrue(
                    is_valid_move(tour[-1], tour[0]),
                    f"Closed tour dari {(r, c)} tidak berakhir di attacking square",
                )


if __name__ == "__main__":
    unittest.main()
