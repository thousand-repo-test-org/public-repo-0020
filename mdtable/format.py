"""Render lists of dicts as aligned GitHub-flavored markdown tables."""

from typing import Any

Alignment = str  # "left" | "right" | "center"


def _cell(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("|", "\\|").replace("\n", " ")


def _separator(width: int, align: Alignment) -> str:
    if align == "right":
        return "-" * (width - 1) + ":"
    if align == "center":
        return ":" + "-" * (width - 2) + ":"
    return "-" * width


def render(rows: list[dict[str, Any]], columns: list[str] | None = None,
           alignments: dict[str, Alignment] | None = None) -> str:
    if not rows:
        return ""
    columns = columns or list(rows[0])
    alignments = alignments or {}
    grid = [[_cell(row.get(col)) for col in columns] for row in rows]
    widths = [
        max(len(col), max((len(r[i]) for r in grid), default=0), 3)
        for i, col in enumerate(columns)
    ]
    lines = [
        "| " + " | ".join(col.ljust(w) for col, w in zip(columns, widths)) + " |",
        "| " + " | ".join(_separator(w, alignments.get(col, "left")) for col, w in zip(columns, widths)) + " |",
    ]
    for r in grid:
        cells = []
        for i, col in enumerate(columns):
            if alignments.get(col) == "right":
                cells.append(r[i].rjust(widths[i]))
            else:
                cells.append(r[i].ljust(widths[i]))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"
