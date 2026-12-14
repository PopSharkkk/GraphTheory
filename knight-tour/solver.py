"""Knight's Tour solver for an 8x8 chessboard (Open & Closed tours)."""

from __future__ import annotations

from typing import List, Optional, Tuple

Position = Tuple[int, int]

KNIGHT_MOVES: Tuple[Position, ...] = (
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2),  (1, 2),
    (2, -1),  (2, 1),
)


def is_valid_move(pos_a: Position, pos_b: Position) -> bool:
    """Return True if pos_b is a legal knight move from pos_a."""
    dr = abs(pos_a[0] - pos_b[0])
    dc = abs(pos_a[1] - pos_b[1])
    return (dr, dc) in ((1, 2), (2, 1))


def get_neighbors(pos: Position, board_size: int = 8) -> List[Position]:
    """Return all legal knight-move neighbors of pos on the board."""
    r, c = pos
    neighbors: List[Position] = []
    for dr, dc in KNIGHT_MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < board_size and 0 <= nc < board_size:
            neighbors.append((nr, nc))
    return neighbors


def get_knight_graph_edges(board_size: int = 8) -> List[Tuple[Position, Position]]:
    """Return all unique undirected edges of the Knight's Graph."""
    edges: List[Tuple[Position, Position]] = []
    for r in range(board_size):
        for c in range(board_size):
            u = (r, c)
            for v in get_neighbors(u, board_size=board_size):
                if u < v:
                    edges.append((u, v))
    return edges


def parse_square(square: str, board_size: int = 8) -> Position:
    """Parse algebraic notation (e.g. 'a1') or 'row,col' (0-indexed) into (row, col)."""
    s = square.strip().lower()
    if "," in s:
        parts = s.split(",")
        if len(parts) != 2:
            raise ValueError(f"Format koordinat tidak valid: {square!r}")
        r, c = int(parts[0].strip()), int(parts[1].strip())
        if not (0 <= r < board_size and 0 <= c < board_size):
            raise ValueError(f"Koordinat di luar papan {board_size}x{board_size}: {square!r}")
        return (r, c)

    if len(s) >= 2 and s[0].isalpha() and s[1:].isdigit():
        col = ord(s[0]) - ord("a")
        row = int(s[1:]) - 1
        if 0 <= row < board_size and 0 <= col < board_size:
            return (row, col)
    raise ValueError(f"Notasi kotak tidak valid: {square!r} (contoh: 'a1' atau '0,0')")


def format_square(pos: Position) -> str:
    """Format (row, col) as algebraic notation (e.g. (0, 0) -> 'a1')."""
    return f"{chr(ord('a') + pos[1])}{pos[0] + 1}"


def solve_knight_tour(
    start: Position = (0, 0),
    closed: bool = False,
    board_size: int = 8,
    max_backtracks: int = 200_000,
) -> Optional[List[Position]]:
    """Find a Knight's Tour on a board_size x board_size board.

    Uses Warnsdorff's heuristic with tie-breaking (distance from center) and
    bounded backtracking. For closed tours, enforces that the final square
    attacks the starting square.
    """
    r0, c0 = start
    if not (0 <= r0 < board_size and 0 <= c0 < board_size):
        raise ValueError(f"Posisi awal {start} di luar papan {board_size}x{board_size}.")

    total = board_size * board_size
    visited = [[False] * board_size for _ in range(board_size)]
    path: List[Position] = [start]
    visited[r0][c0] = True

    center = (board_size - 1) / 2.0
    backtracks = 0

    def degree(r: int, c: int) -> int:
        count = 0
        for dr, dc in KNIGHT_MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < board_size and 0 <= nc < board_size and not visited[nr][nc]:
                count += 1
        return count

    def ordered_neighbors(r: int, c: int, step: int) -> List[Position]:
        candidates = []
        for dr, dc in KNIGHT_MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < board_size and 0 <= nc < board_size and not visited[nr][nc]:
                deg = degree(nr, nc)
                dist_sq = (nr - center) ** 2 + (nc - center) ** 2
                # Tie-breaker: prefer edges/corners (larger dist_sq) so the center stays open.
                candidates.append((deg, -dist_sq, nr, nc))
        candidates.sort()
        return [(nr, nc) for _, _, nr, nc in candidates]

    def backtrack(r: int, c: int, step: int) -> bool:
        nonlocal backtracks
        if step == total:
            return (not closed) or is_valid_move((r, c), start)

        # Closed tour requires at least one unvisited neighbor of start to remain.
        if closed and step < total:
            has_return_square = any(
                0 <= r0 + dr < board_size
                and 0 <= c0 + dc < board_size
                and not visited[r0 + dr][c0 + dc]
                for dr, dc in KNIGHT_MOVES
            )
            if not has_return_square:
                return False

        for nr, nc in ordered_neighbors(r, c, step):
            visited[nr][nc] = True
            path.append((nr, nc))
            if backtrack(nr, nc, step + 1):
                return True
            path.pop()
            visited[nr][nc] = False
            backtracks += 1
            if backtracks >= max_backtracks:
                return False
        return False

    if backtrack(r0, c0, 1):
        return path
    return None
