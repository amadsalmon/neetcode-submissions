"""The SVG diagram of how a submission turns into an updated README."""

from __future__ import annotations

from dataclasses import dataclass
from xml.sax.saxutils import escape

from charts import ACCENT_COLOR, FONT_FAMILY, TEXT_COLOR

WIDTH, HEIGHT = 900, 250
CARD_WIDTH, CARD_HEIGHT, CARD_GAP = 150, 130, 26
LEFT_MARGIN, CARD_TOP = 20, 72
NUMBER_COLOR = "#0d1117"
NEETCODE_LABEL = "NEETCODE"
AUTOMATION_LABEL = "AUTOMATION I SET UP"


@dataclass(frozen=True)
class Step:
    title: str
    lines: tuple[str, ...]
    by_neetcode: bool = False


STEPS = (
    Step("Submit", ("I solve a problem", "on NeetCode"), by_neetcode=True),
    Step("Sync", ("NeetCode's GitHub", "Sync pushes the", "solution here"), by_neetcode=True),
    Step("Trigger", ("A GitHub Action", "starts after every", "push and every", "Monday")),
    Step("Build", ("A script reads the", "folders and git", "history, then sorts", "problems by topic")),
    Step("Publish", ("The README and", "charts are rebuilt", "and committed")),
)


def pipeline_diagram() -> str:
    parts = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{HEIGHT}' "
        f"viewBox='0 0 {WIDTH} {HEIGHT}' role='img' aria-label='How this repository maintains itself'>",
        f"<g font-family='{FONT_FAMILY}' fill='{TEXT_COLOR}'>",
    ]
    neetcode = [i for i, step in enumerate(STEPS) if step.by_neetcode]
    automation = [i for i, step in enumerate(STEPS) if not step.by_neetcode]
    parts += _group_label(NEETCODE_LABEL, neetcode, TEXT_COLOR)
    parts += _group_label(AUTOMATION_LABEL, automation, ACCENT_COLOR)
    for index, step in enumerate(STEPS):
        parts += _card(index, step)
        if index < len(STEPS) - 1:
            parts.append(_arrow(index))
    return "\n".join([*parts, "</g>", "</svg>"]) + "\n"


def _card_x(index: int) -> int:
    return LEFT_MARGIN + index * (CARD_WIDTH + CARD_GAP)


def _group_label(label: str, indexes: list[int], color: str) -> list[str]:
    start = _card_x(indexes[0])
    width = _card_x(indexes[-1]) + CARD_WIDTH - start
    return [
        f"<text x='{start}' y='34' font-size='11' font-weight='700' letter-spacing='1.2' fill='{color}'>{label}</text>",
        f"<rect x='{start}' y='44' width='{width}' height='3' rx='1.5' fill='{color}'/>",
    ]


def _card(index: int, step: Step) -> list[str]:
    color = TEXT_COLOR if step.by_neetcode else ACCENT_COLOR
    x = _card_x(index)
    card = [
        f"<rect x='{x}' y='{CARD_TOP}' width='{CARD_WIDTH}' height='{CARD_HEIGHT}' rx='14' "
        f"fill='{color}' fill-opacity='0.10' stroke='{color}' stroke-opacity='0.45'/>",
        f"<circle cx='{x + 24}' cy='{CARD_TOP + 26}' r='11' fill='{color}'/>",
        f"<text x='{x + 24}' y='{CARD_TOP + 30}' font-size='12' font-weight='700' text-anchor='middle' "
        f"fill='{NUMBER_COLOR}'>{index + 1}</text>",
        f"<text x='{x + 42}' y='{CARD_TOP + 31}' font-size='14' font-weight='600' fill='{color}'>"
        f"{escape(step.title)}</text>",
    ]
    for row, line in enumerate(step.lines):
        card.append(f"<text x='{x + 14}' y='{CARD_TOP + 58 + row * 17}' font-size='12'>{escape(line)}</text>")
    return card


def _arrow(index: int) -> str:
    start_x = _card_x(index) + CARD_WIDTH + 4
    middle_y = CARD_TOP + CARD_HEIGHT / 2
    return (
        f"<path d='M{start_x} {middle_y} h{CARD_GAP - 12} m-5 -5 l5 5 l-5 5' fill='none' "
        f"stroke='{TEXT_COLOR}' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/>"
    )
