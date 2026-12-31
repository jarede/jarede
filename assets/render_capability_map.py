#!/usr/bin/env python3
"""Render the capability-stack diagram as theme-aware SVGs (light + dark).

Single source of truth: edit LAYERS below, run this script, commit both SVGs.

    python3 assets/render_capability_map.py

No dependencies beyond the Python standard library. Layout, chip wrapping, and
bounds validation are computed automatically from text metrics.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Content — edit here and rerun this script.
# ---------------------------------------------------------------------------

HEADER_LEFT = "Capability stack"
HEADER_RIGHT = "four durable domains \u00b7 representative stack"

LAYERS = [
    {
        "key": "systems",
        "number": "01",
        "title": "Systems & Native FFI",
        "purpose": "Drivers, CLIs, terminal tooling",
        "evidence": "blood-odpi \u00b7 blood-ldap \u00b7 Rust CLIs",
        "items": [
            "Blood (FFI, C11 shims, dlopen)",
            "Rust (CLIs, async, POSIX TUI)",
            "C11",
            "ODPI-C",
            "OpenLDAP libldap",
        ],
    },
    {
        "key": "data",
        "number": "02",
        "title": "Backend & Data Engineering",
        "purpose": "Services, pipelines, SQL reporting",
        "evidence": "retail, supply-chain & ERP platforms",
        "items": [
            "Python (FastAPI, Polars, Pydantic, oracledb)",
            "uv / ruff / pytest",
            "Apache Airflow",
            "Oracle SQL / PL-SQL",
            "SQLite",
        ],
    },
    {
        "key": "ai",
        "number": "03",
        "title": "AI Agent Engineering",
        "purpose": "Multi-harness agent workflows",
        "evidence": "skills, playbooks & routing",
        "items": [
            "Claude Code",
            "OpenCode",
            "Antigravity",
            "MCP (incl. native stdio shims)",
            "Structured skills & playbooks",
            "Multi-model orchestration",
        ],
    },
    {
        "key": "ops",
        "number": "04",
        "title": "Delivery & Operations",
        "purpose": "Builds, releases, observability",
        "evidence": "cross-platform releases & logs",
        "items": [
            "Docker / Compose",
            "GitLab CI",
            "GitHub Actions (cross-platform releases)",
            "Structured observability",
        ],
    },
]

THEMES = {
    "light": {
        "canvas": "#f6f8fa",
        "card": "#ffffff",
        "card_stroke": "#d0d7de",
        "divider": "#e4e8ec",
        "text": "#1f2328",
        "muted": "#59636e",
        "accents": {
            "systems": "#2f54c9",
            "data": "#0b7285",
            "ai": "#6741d9",
            "ops": "#b54708",
        },
    },
    "dark": {
        "canvas": "#0d1117",
        "card": "#161b22",
        "card_stroke": "#30363d",
        "divider": "#262c36",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "accents": {
            "systems": "#7c9aff",
            "data": "#4cc9d6",
            "ai": "#b197fc",
            "ops": "#ffb454",
        },
    },
}

# ---------------------------------------------------------------------------
# Layout constants (sized cleanly for GitHub's ~830px README column)
# ---------------------------------------------------------------------------

WIDTH = 830
MARGIN = 18
CARD_W = WIDTH - 2 * MARGIN
CARD_GAP = 12
CARD_RADIUS = 12
CARD_PAD_X = 18
CARD_PAD_Y = 15

HEADER_TOP = 14
HEADER_H = 28

LEFT_COL_W = 232
DIVIDER_OFFSET = LEFT_COL_W + 16
RIGHT_PAD = 18
CHIP_H = 28
CHIP_GAP_X = 8
CHIP_GAP_Y = 8
CHIP_RADIUS = 8
CHIP_FONT = 12.5
CHIP_PAD_L = 11
CHIP_DOT_R = 3
CHIP_DOT_TO_TEXT = 7
CHIP_PAD_R = 10
CHIP_SAFETY = 10

TITLE_FONT = 15.5
TITLE_LINE_H = 20
PURPOSE_FONT = 12
PURPOSE_LINE_H = 16
EVIDENCE_FONT = 11
EVIDENCE_LINE_H = 15
BADGE_W = 32
BADGE_H = 20
BADGE_FONT = 10.5

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', "
    "Helvetica, Arial, sans-serif"
)
FONT_MONO = (
    "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
)

# ---------------------------------------------------------------------------
# Conservative text-width estimator for system UI fonts
# ---------------------------------------------------------------------------

WIDE = set("mwMW")
NARROW = set("iljI.,:;'|!()[]")
MID_NARROW = set("frt-")


def text_width(s: str, size: float, bold: bool = False, mono: bool = False) -> float:
    if mono:
        return len(s) * size * 0.62
    units = 0.0
    for ch in s:
        if ch == " ":
            units += 0.28
        elif ch in NARROW:
            units += 0.28
        elif ch in MID_NARROW:
            units += 0.36
        elif ch in WIDE:
            units += 0.86
        elif ch.isupper():
            units += 0.66
        elif ch.isdigit():
            units += 0.57
        elif ch in "&/\u00b7":
            units += 0.52
        elif ch == "\u2192":
            units += 0.82
        else:
            units += 0.53
    return units * size * (1.07 if bold else 1.0)


def wrap(s: str, max_w: float, size: float, bold: bool = False) -> list[str]:
    words = s.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if text_width(trial, size, bold) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def blend(bg: str, fg: str, alpha: float) -> str:
    """Alpha-blend fg over bg (both #rrggbb)."""

    def rgb(h: str) -> tuple[int, int, int]:
        h = h.lstrip("#")
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    br, bg_, bb = rgb(bg)
    fr, fg_, fb = rgb(fg)
    r = round(fr * alpha + br * (1 - alpha))
    g = round(fg_ * alpha + bg_ * (1 - alpha))
    b = round(fb * alpha + bb * (1 - alpha))
    return f"#{r:02x}{g:02x}{b:02x}"


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------


def render(theme_name: str) -> str:
    t = THEMES[theme_name]
    parts: list[str] = []

    left_panel_w = LEFT_COL_W - CARD_PAD_X
    divider_x = MARGIN + DIVIDER_OFFSET
    right_x = divider_x + 16
    right_w = MARGIN + CARD_W - RIGHT_PAD - right_x

    cards = []
    for layer in LAYERS:
        accent = t["accents"][layer["key"]]
        title_lines = wrap(layer["title"], left_panel_w, TITLE_FONT, bold=True)
        purpose_lines = wrap(layer["purpose"], left_panel_w, PURPOSE_FONT)
        evidence_text = f"\u2192 {layer['evidence']}"
        evidence_lines = wrap(evidence_text, left_panel_w, EVIDENCE_FONT)

        left_h = BADGE_H + 10 + len(title_lines) * TITLE_LINE_H
        if purpose_lines:
            left_h += 4 + len(purpose_lines) * PURPOSE_LINE_H
        if evidence_lines:
            left_h += 8 + len(evidence_lines) * EVIDENCE_LINE_H

        rows: list[list[tuple[str, float]]] = []
        cur_row: list[tuple[str, float]] = []
        cur_w = 0.0
        for item in layer["items"]:
            w = round(
                CHIP_PAD_L
                + CHIP_DOT_R * 2
                + CHIP_DOT_TO_TEXT
                + text_width(item, CHIP_FONT)
                + CHIP_PAD_R
                + CHIP_SAFETY,
                1,
            )
            if w > right_w:
                raise ValueError(
                    f"Chip '{item}' ({w}px) exceeds right column width ({right_w}px)"
                )
            extra = CHIP_GAP_X if cur_row else 0.0
            if cur_row and cur_w + extra + w > right_w:
                rows.append(cur_row)
                cur_row = []
                cur_w = 0.0
                extra = 0.0
            cur_row.append((item, w))
            cur_w += extra + w
        if cur_row:
            rows.append(cur_row)

        chips_h = len(rows) * CHIP_H + (len(rows) - 1) * CHIP_GAP_Y
        content_h = max(left_h, chips_h)
        card_h = content_h + 2 * CARD_PAD_Y
        cards.append(
            {
                "layer": layer,
                "accent": accent,
                "title_lines": title_lines,
                "purpose_lines": purpose_lines,
                "evidence_lines": evidence_lines,
                "rows": rows,
                "chips_h": chips_h,
                "card_h": card_h,
            }
        )

    cards_top = HEADER_TOP + HEADER_H
    total_h = (
        cards_top
        + sum(c["card_h"] for c in cards)
        + CARD_GAP * (len(cards) - 1)
        + MARGIN
    )

    # Header inside canvas.
    parts.append(
        f'<text x="{MARGIN}" y="{HEADER_TOP + 15}" class="mono" font-size="11" '
        f'font-weight="600" letter-spacing="1.6" fill="{t["muted"]}">'
        f"{escape(HEADER_LEFT.upper())}</text>"
    )
    parts.append(
        f'<text x="{WIDTH - MARGIN}" y="{HEADER_TOP + 15}" font-size="11.5" '
        f'text-anchor="end" fill="{t["muted"]}">{escape(HEADER_RIGHT)}</text>'
    )

    y = cards_top
    for c in cards:
        layer = c["layer"]
        accent = c["accent"]
        card_h = c["card_h"]
        x0 = MARGIN

        parts.append(
            f'<rect x="{x0}" y="{y}" width="{CARD_W}" height="{card_h}" '
            f'rx="{CARD_RADIUS}" fill="{t["card"]}" stroke="{t["card_stroke"]}" '
            f'stroke-width="1"/>'
        )
        parts.append(
            f'<line x1="{divider_x}" y1="{y + CARD_PAD_Y}" x2="{divider_x}" '
            f'y2="{y + card_h - CARD_PAD_Y}" stroke="{t["divider"]}" stroke-width="1"/>'
        )

        # Left column: badge, title, purpose, in-practice evidence.
        bx = x0 + CARD_PAD_X
        by = y + CARD_PAD_Y
        parts.append(
            f'<rect x="{bx}" y="{by}" width="{BADGE_W}" height="{BADGE_H}" rx="6" '
            f'fill="{blend(t["card"], accent, 0.16)}"/>'
        )
        parts.append(
            f'<text x="{bx + BADGE_W / 2:.1f}" y="{by + 14}" class="mono" '
            f'font-size="{BADGE_FONT}" font-weight="700" text-anchor="middle" '
            f'fill="{accent}">{escape(layer["number"])}</text>'
        )

        ty = by + BADGE_H + 10 + TITLE_FONT - 3
        for line in c["title_lines"]:
            parts.append(
                f'<text x="{bx}" y="{ty}" font-size="{TITLE_FONT}" '
                f'font-weight="600" letter-spacing="-0.1" fill="{t["text"]}">'
                f"{escape(line)}</text>"
            )
            ty += TITLE_LINE_H

        py = ty - TITLE_LINE_H + 4 + PURPOSE_FONT
        for line in c["purpose_lines"]:
            parts.append(
                f'<text x="{bx}" y="{py}" font-size="{PURPOSE_FONT}" '
                f'fill="{t["muted"]}">{escape(line)}</text>'
            )
            py += PURPOSE_LINE_H

        ey = py - PURPOSE_LINE_H + 8 + EVIDENCE_FONT
        for line in c["evidence_lines"]:
            parts.append(
                f'<text x="{bx}" y="{ey}" font-size="{EVIDENCE_FONT}" '
                f'font-weight="500" fill="{accent}">{escape(line)}</text>'
            )
            ey += EVIDENCE_LINE_H

        # Right column: vertically centered stack chips.
        chip_bg = blend(t["card"], accent, 0.10 if theme_name == "light" else 0.20)
        chip_stroke = blend(t["card"], accent, 0.28 if theme_name == "light" else 0.42)
        cy = y + (card_h - c["chips_h"]) / 2
        for row in c["rows"]:
            cx = right_x
            for item, w in row:
                if cx + w > MARGIN + CARD_W - RIGHT_PAD + 0.5:
                    raise ValueError(f"Chip '{item}' overflows card boundary")
                parts.append(
                    f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{w:.1f}" height="{CHIP_H}" '
                    f'rx="{CHIP_RADIUS}" fill="{chip_bg}" stroke="{chip_stroke}" '
                    f'stroke-width="1"/>'
                )
                parts.append(
                    f'<circle cx="{cx + CHIP_PAD_L:.1f}" cy="{cy + CHIP_H / 2:.1f}" '
                    f'r="{CHIP_DOT_R}" fill="{accent}"/>'
                )
                parts.append(
                    f'<text x="{cx + CHIP_PAD_L + CHIP_DOT_R * 2 + CHIP_DOT_TO_TEXT:.1f}" '
                    f'y="{cy + CHIP_H / 2 + CHIP_FONT * 0.35:.1f}" '
                    f'font-size="{CHIP_FONT}" fill="{t["text"]}">{escape(item)}</text>'
                )
                cx += w + CHIP_GAP_X
            cy += CHIP_H + CHIP_GAP_Y

        y += card_h + CARD_GAP

    title = "Capability stack: four durable engineering domains and their representative stack"
    desc_bits = [
        f"{layer['number']} {layer['title']} ({layer['purpose']}; {layer['evidence']}): "
        + ", ".join(layer["items"])
        for layer in LAYERS
    ]
    desc = ". ".join(desc_bits) + "."

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {total_h}" '
        f'width="{WIDTH}" height="{total_h}" role="img" '
        f'aria-labelledby="cm-title cm-desc">',
        f'<title id="cm-title">{escape(title)}</title>',
        f'<desc id="cm-desc">{escape(desc)}</desc>',
        "<style>"
        f"text {{ font-family: {FONT_SANS}; }}"
        f".mono {{ font-family: {FONT_MONO}; }}"
        "</style>",
        f'<rect x="0" y="0" width="{WIDTH}" height="{total_h}" '
        f'rx="16" fill="{t["canvas"]}"/>',
        *parts,
        "</svg>",
    ]
    return "\n".join(svg) + "\n"


def main() -> None:
    for theme in ("light", "dark"):
        out = OUT_DIR / f"capability-map-{theme}.svg"
        out.write_text(render(theme), encoding="utf-8")
        print(f"wrote {out.relative_to(OUT_DIR.parent)}")


if __name__ == "__main__":
    main()
