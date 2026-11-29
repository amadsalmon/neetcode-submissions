"""SVG charts embedded in the README.

The colours stay readable on both GitHub's light and dark themes.
"""

from __future__ import annotations

import colorsys
import math
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from datetime import date, timedelta
from xml.sax.saxutils import escape

WIDTH = 900
LEFT_MARGIN = 44
ACCENT_COLOR = "#5aa9f0"
ACCENT_HUE = 207
PALETTE_HUE_STEP = 22
PALETTE_SATURATION = 0.72
PALETTE_LIGHTNESS = 0.68
SEGMENT_TEXT_COLOR = "#0d1117"
TEXT_COLOR = "#8b949e"
STACK_TOP, STACK_HEIGHT, MIN_LABELED_SEGMENT = 62, 44, 46
LEGEND_TOP, LEGEND_ROW_HEIGHT, LEGEND_COLUMNS, LEGEND_COLUMN_WIDTH = 150, 24, 2, 410
FONT_FAMILY = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"
Y_AXIS_STEPS = (1, 2, 5, 10, 20, 50, 100)
MAX_Y_AXIS_LABELS = 4


def week_start(day: date) -> date:
    return day - timedelta(days=day.weekday())


def solved_per_week(first_submission_days: Iterable[date], today: date, weeks: int) -> list[tuple[date, int]]:
    """Count the problems first submitted in each of the last `weeks` weeks, oldest first."""
    counts = Counter(week_start(day) for day in first_submission_days)
    current_week = week_start(today)
    starts = [current_week - timedelta(weeks=weeks - 1 - offset) for offset in range(weeks)]
    return [(start, counts.get(start, 0)) for start in starts]


def weekly_chart(buckets: Sequence[tuple[date, int]]) -> str:
    total = sum(count for _, count in buckets)
    subtitle = f"Last {len(buckets)} weeks: {total} {_pluralize(total, 'problem')}"
    height, top, bottom, right = 260, 52, 34, 16
    plot_width, plot_height = WIDTH - LEFT_MARGIN - right, height - top - bottom
    step = _y_axis_step(max((count for _, count in buckets), default=0))
    y_max = step * max(1, math.ceil(max((count for _, count in buckets), default=0) / step))
    y_of = lambda value: top + plot_height - plot_height * value / y_max  # noqa: E731

    parts = _open("Problems solved per week", subtitle, height)
    for value in range(0, y_max + 1, step):
        parts.append(_grid_line(y_of(value), plot_width))
        parts.append(_text(LEFT_MARGIN - 8, y_of(value) + 4, str(value), size=11, anchor="end"))

    slot = plot_width / len(buckets)
    bar_width = slot - 16
    for index, (start, count) in enumerate(buckets):
        x = LEFT_MARGIN + index * slot + 8
        center = x + bar_width / 2
        if count:
            parts.append(
                f"<rect x='{x:.1f}' y='{y_of(count):.1f}' width='{bar_width:.1f}' "
                f"height='{plot_height * count / y_max:.1f}' rx='2' fill='{ACCENT_COLOR}'>"
                f"<title>Week of {start:%b} {start.day}: {count}</title></rect>"
            )
            parts.append(_text(center, y_of(count) - 5, str(count), size=11, anchor="middle"))
        parts.append(_text(center, height - 12, f"{start:%b} {start.day}", size=11, anchor="middle"))

    if total == 0:
        message = f"{len(buckets)} quiet weeks. Your keyboard misses you."
        parts.append(_text(LEFT_MARGIN + plot_width / 2, top + plot_height / 2, message, size=14, anchor="middle"))
    return _close(parts)


def topic_chart(counts: Mapping[str, int], uncategorized: int = 0) -> str:
    """One stacked bar with a segment per topic, and a legend that lists every topic."""
    rows = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    total = sum(counts.values())
    subtitle = f"{total} data structures and algorithms problems"
    if uncategorized:
        subtitle += f" ({uncategorized} not yet categorized)"
    legend_rows = max(1, math.ceil(len(rows) / LEGEND_COLUMNS))
    height = LEGEND_TOP + legend_rows * LEGEND_ROW_HEIGHT + 8
    colors = soft_palette(len(rows))
    share = lambda count: round(100 * count / total)  # noqa: E731

    parts = _open("Share of problems by topic", subtitle, height)
    x = float(LEFT_MARGIN)
    bar_room = WIDTH - 2 * LEFT_MARGIN
    for (topic, count), color in zip(rows, colors):
        width = bar_room * count / total
        parts.append(
            f"<rect x='{x:.1f}' y='{STACK_TOP}' width='{max(width - 2, 1):.1f}' height='{STACK_HEIGHT}' rx='6' "
            f"fill='{color}'><title>{escape(topic)}: {count}</title></rect>"
        )
        if width > MIN_LABELED_SEGMENT:
            parts.append(
                f"<text x='{x + width / 2 - 1:.1f}' y='{STACK_TOP + 27}' font-size='12' font-weight='700' "
                f"text-anchor='middle' fill='{SEGMENT_TEXT_COLOR}'>{share(count)}%</text>"
            )
        x += width

    for index, ((topic, count), color) in enumerate(zip(rows, colors)):
        column, row = divmod(index, legend_rows)
        left = LEFT_MARGIN + column * LEGEND_COLUMN_WIDTH
        baseline = LEGEND_TOP + row * LEGEND_ROW_HEIGHT
        parts.append(f"<circle cx='{left + 6}' cy='{baseline - 4}' r='6' fill='{color}'/>")
        parts.append(_text(left + 20, baseline, topic, size=13))
        parts.append(_text(left + LEGEND_COLUMN_WIDTH - 30, baseline, f"{share(count)}%  ({count})", size=13, anchor="end"))
    return _close(parts)


def soft_palette(size: int) -> list[str]:
    """Soft, evenly spaced colors that start at the accent, so neighbouring segments differ."""
    colors = []
    for index in range(size):
        hue = ((ACCENT_HUE + index * PALETTE_HUE_STEP) % 360) / 360
        red, green, blue = colorsys.hls_to_rgb(hue, PALETTE_LIGHTNESS, PALETTE_SATURATION)
        colors.append(f"#{round(red * 255):02x}{round(green * 255):02x}{round(blue * 255):02x}")
    if colors:
        colors[0] = ACCENT_COLOR
    return colors


def _y_axis_step(top_value: int) -> int:
    for step in Y_AXIS_STEPS:
        if top_value / step <= MAX_Y_AXIS_LABELS:
            return step
    return Y_AXIS_STEPS[-1]


def _pluralize(count: int, noun: str) -> str:
    return noun if count == 1 else f"{noun}s"


def _open(title: str, subtitle: str, height: int) -> list[str]:
    return [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{height}' "
        f"viewBox='0 0 {WIDTH} {height}' role='img' aria-label='{escape(title)}'>",
        f"<g font-family='{FONT_FAMILY}' fill='{TEXT_COLOR}'>",
        _text(LEFT_MARGIN, 22, title, size=15, weight=600),
        _text(LEFT_MARGIN, 40, subtitle),
    ]


def _close(parts: list[str]) -> str:
    return "\n".join([*parts, "</g>", "</svg>"]) + "\n"


def _grid_line(y: float, plot_width: float) -> str:
    return (
        f"<line x1='{LEFT_MARGIN}' x2='{LEFT_MARGIN + plot_width}' y1='{y:.1f}' y2='{y:.1f}' "
        f"stroke='{TEXT_COLOR}' stroke-opacity='0.25'/>"
    )


def _text(x: float, y: float, content: str, size: int = 12, anchor: str = "start", weight: int | None = None) -> str:
    weight_attribute = f" font-weight='{weight}'" if weight else ""
    return (
        f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' text-anchor='{anchor}'{weight_attribute}>"
        f"{escape(content)}</text>"
    )
