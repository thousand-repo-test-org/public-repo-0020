"""Numeric column summaries appended as a footer row."""

from typing import Any

from .format import render


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def render_with_totals(rows: list[dict[str, Any]], columns: list[str] | None = None) -> str:
    if not rows:
        return ""
    columns = columns or list(rows[0])
    totals: dict[str, Any] = {}
    for col in columns:
        values = [row[col] for row in rows if _is_number(row.get(col))]
        totals[col] = sum(values) if values else ""
    first_col = columns[0]
    if not _is_number(rows[0].get(first_col)):
        totals[first_col] = "Total"
    footer_rows = rows + [totals]
    alignments = {
        col: "right"
        for col in columns
        if all(_is_number(row.get(col)) or row.get(col) in (None, "") for row in rows)
    }
    return render(footer_rows, columns, alignments)
