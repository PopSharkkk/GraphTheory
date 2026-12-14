"""Matplotlib visualization for Knight's Tour routes (Open & Closed)."""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle

from solver import Position, format_square, get_knight_graph_edges, get_neighbors


def _draw_board(
    ax: plt.Axes,
    board_size: int = 8,
    chessboard: bool = False,
) -> None:
    """Draw the 8x8 grid (clean white grid like reference, or shaded chessboard)."""
    ax.set_xlim(0, board_size)
    ax.set_ylim(0, board_size)
    ax.set_aspect("equal")

    for r in range(board_size):
        for c in range(board_size):
            if chessboard:
                color = "#F0D9B5" if (r + c) % 2 == 1 else "#B58863"
                alpha = 0.55
            else:
                color = "#FFFFFF"
                alpha = 1.0
            ax.add_patch(
                Rectangle(
                    (c, r),
                    1,
                    1,
                    facecolor=color,
                    edgecolor="#B0B0B0",
                    linewidth=0.8,
                    alpha=alpha,
                    zorder=1,
                )
            )

    ax.add_patch(
        Rectangle(
            (0, 0),
            board_size,
            board_size,
            fill=False,
            edgecolor="#333333",
            linewidth=1.5,
            zorder=2,
        )
    )

    ax.set_xticks([i + 0.5 for i in range(board_size)])
    ax.set_xticklabels([chr(ord("a") + i) for i in range(board_size)], fontsize=9)
    ax.set_yticks([i + 0.5 for i in range(board_size)])
    ax.set_yticklabels([str(i + 1) for i in range(board_size)], fontsize=9)
    ax.tick_params(length=0)


def _center_coords(tour: List[Position]) -> tuple[List[float], List[float]]:
    xs = [c + 0.5 for _, c in tour]
    ys = [r + 0.5 for r, _ in tour]
    return xs, ys


def _draw_knight_graph_edges(
    ax: plt.Axes,
    board_size: int = 8,
    color: str = "#CBD5E1",
    linewidth: float = 0.75,
    alpha: float = 0.85,
) -> None:
    """Draw all undirected edges of the Knight's Graph as a LineCollection."""
    edges = get_knight_graph_edges(board_size=board_size)
    segments = [((c1 + 0.5, r1 + 0.5), (c2 + 0.5, r2 + 0.5)) for (r1, c1), (r2, c2) in edges]
    ax.add_collection(LineCollection(segments, colors=color, linewidths=linewidth, alpha=alpha, zorder=2))


def draw_knight_graph_on_axes(
    ax: plt.Axes,
    start: Position,
    tour: Optional[List[Position]] = None,
    closed: bool = False,
    board_size: int = 8,
    title: Optional[str] = None,
) -> None:
    """Render the Knight's Graph (round vertices & edges) with optional DFS tour path."""
    ax.set_xlim(0, board_size)
    ax.set_ylim(0, board_size)
    ax.set_aspect("equal")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xticks([i + 0.5 for i in range(board_size)])
    ax.set_xticklabels([chr(ord("a") + i) for i in range(board_size)], fontsize=9)
    ax.set_yticks([i + 0.5 for i in range(board_size)])
    ax.set_yticklabels([str(i + 1) for i in range(board_size)], fontsize=9)
    ax.tick_params(length=0)

    _draw_knight_graph_edges(ax, board_size=board_size, color="#CBD5E1", linewidth=0.8, alpha=0.85)

    if tour and len(tour) > 1:
        xs, ys = _center_coords(tour)
        ax.plot(xs[:-1], ys[:-1], color="#2563EB", linewidth=2.0, zorder=3)
        ax.annotate(
            "",
            xy=(xs[-1], ys[-1]),
            xytext=(xs[-2], ys[-2]),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.5,head_width=0.28",
                color="#2563EB",
                lw=2.0,
                shrinkA=0,
                shrinkB=6,
            ),
            zorder=4,
        )
        if closed:
            ax.annotate(
                "",
                xy=(xs[0], ys[0]),
                xytext=(xs[-1], ys[-1]),
                arrowprops=dict(
                    arrowstyle="-|>,head_length=0.5,head_width=0.28",
                    color="#D62828",
                    lw=2.0,
                    linestyle="--",
                    shrinkA=6,
                    shrinkB=6,
                ),
                zorder=4,
            )
    else:
        neighbors = sorted(get_neighbors(start, board_size=board_size), key=format_square)
        sx, sy = start[1] + 0.5, start[0] + 0.5
        for nr, nc in neighbors:
            ax.plot([sx, nc + 0.5], [sy, nr + 0.5], color="#2563EB", linewidth=2.2, zorder=4)

    end_pos = tour[-1] if tour else None
    step_map = {pos: idx for idx, pos in enumerate(tour, start=1)} if tour else {}
    neighbor_set = set(get_neighbors(start, board_size=board_size)) if not tour else set()

    for r in range(board_size):
        for c in range(board_size):
            pos = (r, c)
            x, y = c + 0.5, r + 0.5
            if pos == start:
                face, edge, text_col = "#1A1A1A", "#1A1A1A", "#FFFFFF"
            elif pos == end_pos:
                face, edge, text_col = "#D62828", "#D62828", "#FFFFFF"
            elif tour or pos in neighbor_set:
                face, edge, text_col = "#DBEAFE", "#2563EB", "#1E40AF"
            else:
                face, edge, text_col = "#FFFFFF", "#475569", "#1E293B"

            label = str(step_map[pos]) if pos in step_map else format_square(pos)
            ax.scatter([x], [y], s=270, facecolor=face, edgecolor=edge, linewidths=1.2, zorder=5)
            ax.text(
                x, y, label,
                fontsize=7.0, fontweight="bold", color=text_col,
                ha="center", va="center", zorder=6,
            )

    if title is None:
        if tour:
            kind = "Closed DFS" if closed else "Open DFS"
            title = f"Knight's Graph + {kind}: {format_square(start)} -> {format_square(tour[-1])}"
        else:
            neighbor_labels = ", ".join(format_square(n) for n in sorted(neighbor_set, key=format_square))
            title = f"Knight's Graph (64 Vertices, 168 Edges): {format_square(start)} -> [{neighbor_labels}]"
    ax.set_title(title, fontsize=11, fontweight="bold", pad=10)

    ax.scatter([], [], s=120, facecolor="#1A1A1A", edgecolor="#1A1A1A", label=f"Start ({format_square(start)})")
    if tour:
        ax.scatter([], [], s=120, facecolor="#D62828", edgecolor="#D62828", label=f"End ({format_square(tour[-1])})")
        ax.plot([], [], color="#2563EB", linewidth=2.0, label="DFS Tour Path")
        if closed:
            ax.plot([], [], color="#D62828", linewidth=2.0, linestyle="--", label="Return Edge")
    else:
        ax.plot([], [], color="#CBD5E1", linewidth=1.3, label="Knight Edges (168)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=4, frameon=False, fontsize=8)


def plot_tour_with_graph(
    tour: List[Position],
    closed: bool = False,
    board_size: int = 8,
    chessboard: bool = False,
    show_numbers: bool = False,
    save_path: Optional[str | Path] = None,
    show: bool = True,
) -> plt.Figure:
    """Plot the chessboard tour on the left and the Knight's Graph with DFS path on the right."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.2))
    kind = "Closed Tour" if closed else "Open Tour"
    draw_tour_on_axes(
        ax1, tour, closed=closed, board_size=board_size,
        chessboard=chessboard, show_numbers=show_numbers,
        title=f"Papan {kind}: {format_square(tour[0])} -> {format_square(tour[-1])}",
    )
    draw_knight_graph_on_axes(
        ax2, start=tour[0], tour=tour, closed=closed, board_size=board_size,
        title=f"Knight's Graph (DFS {kind})",
    )
    fig.subplots_adjust(top=0.91, bottom=0.13, left=0.04, right=0.98, wspace=0.14)
    if save_path:
        fig.savefig(save_path, dpi=200)
    if show:
        plt.show()
    else:
        plt.close(fig)
    return fig


def plot_knight_graph(
    start: Position,
    board_size: int = 8,
    save_path: Optional[str | Path] = None,
    show: bool = True,
) -> plt.Figure:
    """Plot the standalone Knight's Graph highlighting edges from start."""
    fig, ax = plt.subplots(figsize=(7.0, 7.2))
    draw_knight_graph_on_axes(ax, start=start, board_size=board_size)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)
    return fig


def draw_tour_on_axes(
    ax: plt.Axes,
    tour: List[Position],
    closed: bool = False,
    board_size: int = 8,
    chessboard: bool = False,
    show_numbers: bool = False,
    title: Optional[str] = None,
) -> None:
    """Render a complete Knight's Tour route on a given Matplotlib Axes."""
    _draw_board(ax, board_size=board_size, chessboard=chessboard)
    xs, ys = _center_coords(tour)

    if len(tour) > 1:
        # Draw all segments except the final move, which uses an arrowhead.
        ax.plot(xs[:-1], ys[:-1], color="#1A1A1A", linewidth=1.6, zorder=3)
        ax.annotate(
            "",
            xy=(xs[-1], ys[-1]),
            xytext=(xs[-2], ys[-2]),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.55,head_width=0.3",
                color="#1A1A1A",
                lw=1.6,
                shrinkA=0,
                shrinkB=0,
            ),
            zorder=4,
        )

    # Dashed return edge from step 64 back to the attacking start square.
    if closed and len(tour) > 1:
        ax.annotate(
            "",
            xy=(xs[0], ys[0]),
            xytext=(xs[-1], ys[-1]),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.5,head_width=0.28",
                color="#D62828",
                lw=1.6,
                linestyle="--",
                shrinkA=0,
                shrinkB=4,
            ),
            zorder=4,
        )

    ax.scatter(
        [xs[0]], [ys[0]],
        s=55, color="#1A1A1A", zorder=5,
        label=f"Start ({format_square(tour[0])})",
    )
    if not closed:
        ax.scatter(
            [xs[-1]], [ys[-1]],
            s=45, color="#D62828", marker="s", zorder=5,
            label=f"End ({format_square(tour[-1])})",
        )
    else:
        ax.scatter(
            [xs[-1]], [ys[-1]],
            s=45, facecolors="none", edgecolors="#D62828", linewidths=1.6, zorder=5,
            label=f"Step 64 ({format_square(tour[-1])}) -> Start",
        )

    if show_numbers:
        for idx, (x, y) in enumerate(zip(xs, ys), start=1):
            ax.text(
                x, y, str(idx),
                fontsize=6.5, fontweight="bold",
                ha="center", va="center",
                color="#003049",
                bbox=dict(boxstyle="circle,pad=0.12", facecolor="white", edgecolor="none", alpha=0.8),
                zorder=6,
            )

    if title is None:
        kind = "Closed Tour" if closed else "Open Tour"
        title = f"{kind}: Start {format_square(tour[0])}, End {format_square(tour[-1])}"
    ax.set_title(title, fontsize=11, fontweight="bold", pad=10)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=2, frameon=False, fontsize=8.5)


def plot_tour(
    tour: List[Position],
    closed: bool = False,
    board_size: int = 8,
    chessboard: bool = False,
    show_numbers: bool = False,
    save_path: Optional[str | Path] = None,
    show: bool = True,
) -> plt.Figure:
    """Plot a single Knight's Tour."""
    fig, ax = plt.subplots(figsize=(6.2, 6.6))
    draw_tour_on_axes(
        ax, tour, closed=closed, board_size=board_size,
        chessboard=chessboard, show_numbers=show_numbers,
    )
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=200, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)
    return fig


def plot_comparison(
    open_tour: List[Position],
    closed_tour: List[Position],
    board_size: int = 8,
    chessboard: bool = False,
    show_numbers: bool = False,
    save_path: Optional[str | Path] = None,
    show: bool = True,
) -> plt.Figure:
    """Plot Open Tour and Closed Tour side by side."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 6.5))
    draw_tour_on_axes(
        ax1, open_tour, closed=False, board_size=board_size,
        chessboard=chessboard, show_numbers=show_numbers,
        title=f"a. Open Tour (Start {format_square(open_tour[0])} -> End {format_square(open_tour[-1])})",
    )
    draw_tour_on_axes(
        ax2, closed_tour, closed=True, board_size=board_size,
        chessboard=chessboard, show_numbers=show_numbers,
        title=f"b. Closed Tour (Start {format_square(closed_tour[0])} -> {format_square(closed_tour[-1])} -> {format_square(closed_tour[0])})",
    )
    fig.suptitle("The Knight's Tour (8 x 8)", fontsize=14, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    if save_path:
        fig.savefig(save_path, dpi=200, bbox_inches="tight")
    if show:
        plt.show()
    else:
        plt.close(fig)
    return fig


def animate_tour(
    tour: List[Position],
    closed: bool = False,
    board_size: int = 8,
    chessboard: bool = True,
    interval_ms: int = 120,
    save_path: Optional[str | Path] = None,
    show: bool = True,
) -> FuncAnimation:
    """Animate the Knight's Tour step by step."""
    fig, ax = plt.subplots(figsize=(6.2, 6.6))
    _draw_board(ax, board_size=board_size, chessboard=chessboard)
    xs, ys = _center_coords(tour)

    (line,) = ax.plot([], [], color="#1A1A1A", linewidth=1.8, zorder=3)
    (knight_dot,) = ax.plot([], [], marker="o", markersize=11, color="#D62828", zorder=5)
    ax.scatter([xs[0]], [ys[0]], s=55, color="#1A1A1A", zorder=4, label=f"Start ({format_square(tour[0])})")

    kind = "Closed Tour" if closed else "Open Tour"
    status_text = ax.set_title(f"{kind}: Step 1/{len(tour)}", fontsize=11, fontweight="bold", pad=10)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), frameon=False, fontsize=9)

    total_frames = len(tour) + (1 if closed else 0)

    def update(frame: int):
        if frame < len(tour):
            line.set_data(xs[: frame + 1], ys[: frame + 1])
            knight_dot.set_data([xs[frame]], [ys[frame]])
            status_text.set_text(
                f"{kind}: Step {frame + 1}/{len(tour)} ({format_square(tour[frame])})"
            )
        else:
            line.set_data(xs + [xs[0]], ys + [ys[0]])
            knight_dot.set_data([xs[0]], [ys[0]])
            status_text.set_text(
                f"{kind}: Kembali ke Start ({format_square(tour[0])})"
            )
        return line, knight_dot, status_text

    anim = FuncAnimation(
        fig,
        update,
        frames=total_frames,
        interval=interval_ms,
        repeat=False,
        blit=False,
    )
    fig.tight_layout()
    if save_path:
        anim.save(str(save_path), dpi=150)
    if show:
        plt.show()
    else:
        plt.close(fig)
    return anim
