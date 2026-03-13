#!/usr/bin/env python3
"""Generate the README demo GIF and social-preview PNG for Socrates.

Run:
    python3 scripts/render_visuals.py

Outputs:
    assets/demo.gif          -- animated terminal demo for the README hero
    assets/social-preview.png -- 1280x640 social card for GitHub
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
GIF_PATH = ASSETS / "demo.gif"
SOCIAL_PATH = ASSETS / "social-preview.png"

# ---------------------------------------------------------------------------
# Color palette  (all within the Socrates teal / deep-green family)
# ---------------------------------------------------------------------------

BG = "#062925"  # canvas background
PANEL = "#0b3b35"  # terminal card fill
INNER_BG = "#072f2a"  # inner terminal area
TITLE_BAR_BG = "#115e59"  # title bar strip
CARD_BG = "#0a332e"  # section card background
ACCENT_BAR_CLR = "#2dd4bf"  # left accent stripe on section cards
MINT = "#99f6e4"  # bright accent text (section headers)
CARD_TEXT = "#e6fffa"  # high-contrast foreground
TEXT = "#dffcf7"  # standard foreground
MUTED = "#83d8cc"  # dimmed text
ACCENT = "#14b8a6"  # teal accent (labels, $ prefix)
FOOTER_CLR = "#5ebaad"  # footer tagline

# ---------------------------------------------------------------------------
# Canvas dimensions
# ---------------------------------------------------------------------------

WIDTH = 1200
HEIGHT = 760  # +40 vs. old 720: breathing room for content

# ---------------------------------------------------------------------------
# Terminal card layout  (all regions computed from edges inward)
# ---------------------------------------------------------------------------

CARD_MARGIN_X = 60
CARD_MARGIN_Y = 44
CARD_LEFT = CARD_MARGIN_X
CARD_RIGHT = WIDTH - CARD_MARGIN_X
CARD_TOP = CARD_MARGIN_Y
CARD_BOTTOM = HEIGHT - CARD_MARGIN_Y
CARD_RADIUS = 28

INNER_PAD = 16
INNER_LEFT = CARD_LEFT + INNER_PAD
INNER_RIGHT = CARD_RIGHT - INNER_PAD
INNER_TOP = CARD_TOP + INNER_PAD
INNER_BOTTOM = CARD_BOTTOM - INNER_PAD
INNER_RADIUS = 20

# Title bar
TITLE_BAR_H = 44
TITLE_BAR_TOP = INNER_TOP
TITLE_BAR_BOT = INNER_TOP + TITLE_BAR_H

# Traffic light dots
DOT_R = 6
DOT_CY = TITLE_BAR_TOP + TITLE_BAR_H // 2
DOT_X0 = INNER_LEFT + 22
DOT_GAP = 22

# Title text (placed well clear of dots)
TITLE_X = DOT_X0 + 3 * DOT_GAP + 14
TITLE_Y = TITLE_BAR_TOP + 12

# Content region
CONTENT_LEFT = INNER_LEFT + 32
CONTENT_RIGHT = INNER_RIGHT - 32
CONTENT_W = CONTENT_RIGHT - CONTENT_LEFT
CONTENT_TOP = TITLE_BAR_BOT + 22

# Prompt area
PROMPT_Y = CONTENT_TOP
PROMPT_LINE_H = 28

# Sections start below prompt + gap
SECTIONS_TOP = PROMPT_Y + PROMPT_LINE_H + 24

# Footer
FOOTER_H = 22
FOOTER_PAD_ABOVE = 18
FOOTER_Y = INNER_BOTTOM - FOOTER_H - 10

# Content safe boundary (sections must stay above this)
CONTENT_SAFE_BOTTOM = FOOTER_Y - FOOTER_PAD_ABOVE

# Section card geometry
SECTION_GAP = 14
SECTION_PAD_X = 16
SECTION_PAD_TOP = 12
SECTION_PAD_BOT = 10
ACCENT_BAR_W = 4
SECTION_RADIUS = 10
SECTION_LINE_H = 28
SECTION_HDR_H = 30

# ---------------------------------------------------------------------------
# Font loading
# ---------------------------------------------------------------------------


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Resolve a monospace font from system paths.

    Tries Menlo (macOS), DejaVu Sans Mono (Linux), and Courier New as
    fallbacks.  For .ttc collections ``index=1`` selects the Bold face.
    """
    candidates: List[Tuple[str, int]] = [
        (
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            0,
        ),
        ("/System/Library/Fonts/Menlo.ttc", 1 if bold else 0),
        ("/System/Library/Fonts/SFNSMono.ttf", 0),
        (
            "/System/Library/Fonts/Supplemental/Courier New Bold.ttf"
            if bold
            else "/System/Library/Fonts/Supplemental/Courier New.ttf",
            0,
        ),
    ]
    for path, index in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size, index=index)
            except Exception:
                continue
    return ImageFont.load_default()


# Font roles
SECTION_HDR_FONT = _load_font(22, bold=True)
LABEL_FONT = _load_font(19, bold=True)
BODY_FONT = _load_font(19)
PROMPT_FONT = _load_font(20)
FOOTER_FONT = _load_font(17)
TITLEBAR_FONT = _load_font(18)
SOCIAL_TITLE_FONT = _load_font(42, bold=True)
SOCIAL_BODY_FONT = _load_font(24)
SOCIAL_SMALL_FONT = _load_font(20)
SOCIAL_TINY_FONT = _load_font(18)

# ---------------------------------------------------------------------------
# Demo content
# ---------------------------------------------------------------------------

USER_PROMPT = '$ socrates "Split this feature across frontend + backend agents"'

Section = Dict[str, Any]

SECTIONS: List[Section] = [
    {
        "header": "Socratic Pass",
        "lines": [
            ("Goal", "Align work without contract drift"),
            ("Risk", "Mismatched payload assumptions"),
            ("Approach", "Define shared contract first"),
        ],
    },
    {
        "header": "Action Plan",
        "lines": [
            ("1.", "Lock the shared interface"),
            ("2.", "Delegate with same constraints"),
        ],
    },
    {
        "header": "Delegation Contract",
        "lines": [
            ("Each agent receives:", "goal / done / constraints / deliverable"),
        ],
    },
]

FOOTER_TAGLINE = "think briefly  \u00b7  plan clearly  \u00b7  act safely"

# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------


def _rounded(
    draw: ImageDraw.ImageDraw,
    box: Tuple[int, int, int, int],
    radius: int,
    fill: str,
    outline: "str | None" = None,
) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline)


def _draw_wrapped(
    draw: ImageDraw.ImageDraw,
    text: str,
    *,
    x: int,
    y: int,
    max_width: int,
    font: ImageFont.FreeTypeFont,
    fill: str,
    line_gap: int = 8,
) -> int:
    """Word-wrap *text* and draw it.  Returns the y after the last line."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        w = draw.textbbox((0, 0), candidate, font=font)[2]
        if w <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        h = draw.textbbox((0, 0), line, font=font)[3]
        y += h + line_gap
    return y


# ---------------------------------------------------------------------------
# Section card renderer
# ---------------------------------------------------------------------------


def _draw_section_card(
    draw: ImageDraw.ImageDraw,
    section: Section,
    *,
    x: int,
    y: int,
    width: int,
    max_bottom: int,
) -> int:
    """Draw one section card and return the y below it (including gap)."""
    header: str = section["header"]  # type: ignore[assignment]
    lines: list[tuple[str, str]] = section["lines"]  # type: ignore[assignment]

    card_h = SECTION_PAD_TOP + SECTION_HDR_H + len(lines) * SECTION_LINE_H + SECTION_PAD_BOT
    card_bottom = min(y + card_h, max_bottom)

    # Card background
    _rounded(draw, (x, y, x + width, card_bottom), SECTION_RADIUS, CARD_BG)

    # Left accent bar
    bar_x = x + 5
    _rounded(
        draw,
        (bar_x, y + 6, bar_x + ACCENT_BAR_W, card_bottom - 6),
        2,
        ACCENT_BAR_CLR,
    )

    # Header
    tx = x + SECTION_PAD_X + ACCENT_BAR_W + 10
    ty = y + SECTION_PAD_TOP
    draw.text((tx, ty), header, font=SECTION_HDR_FONT, fill=MINT)
    ty += SECTION_HDR_H

    # Body lines (label + value)
    for label, value in lines:
        if ty + SECTION_LINE_H > max_bottom:
            break
        draw.text((tx + 14, ty), label, font=LABEL_FONT, fill=ACCENT)
        lw = draw.textbbox((0, 0), label + "  ", font=LABEL_FONT)[2]
        draw.text((tx + 14 + lw, ty), value, font=BODY_FONT, fill=TEXT)
        ty += SECTION_LINE_H

    return card_bottom + SECTION_GAP


# ---------------------------------------------------------------------------
# Terminal frame composer
# ---------------------------------------------------------------------------


def _draw_terminal_chrome(draw: ImageDraw.ImageDraw) -> None:
    """Draw the terminal window chrome (card, inner bg, title bar, dots)."""
    # Outer card
    _rounded(draw, (CARD_LEFT, CARD_TOP, CARD_RIGHT, CARD_BOTTOM), CARD_RADIUS, PANEL)

    # Inner terminal
    _rounded(draw, (INNER_LEFT, INNER_TOP, INNER_RIGHT, INNER_BOTTOM), INNER_RADIUS, INNER_BG)

    # Title bar (top strip with squared-off bottom)
    _rounded(
        draw,
        (INNER_LEFT, TITLE_BAR_TOP, INNER_RIGHT, TITLE_BAR_BOT),
        INNER_RADIUS,
        TITLE_BAR_BG,
    )
    draw.rectangle(
        (INNER_LEFT, TITLE_BAR_BOT - INNER_RADIUS, INNER_RIGHT, TITLE_BAR_BOT),
        fill=TITLE_BAR_BG,
    )

    # Traffic light dots
    for i, color in enumerate(["#f87171", "#fbbf24", "#34d399"]):
        cx = DOT_X0 + i * DOT_GAP
        draw.ellipse((cx - DOT_R, DOT_CY - DOT_R, cx + DOT_R, DOT_CY + DOT_R), fill=color)

    # Title text
    draw.text((TITLE_X, TITLE_Y), "socrates-demo", font=TITLEBAR_FONT, fill=CARD_TEXT)


def _draw_prompt(draw: ImageDraw.ImageDraw, *, show_cursor: bool = False) -> None:
    """Draw the user prompt line."""
    px = CONTENT_LEFT
    py = PROMPT_Y

    # $ prefix
    draw.text((px, py), "$", font=PROMPT_FONT, fill=ACCENT)
    dollar_w = draw.textbbox((0, 0), "$ ", font=PROMPT_FONT)[2]

    # Command text
    cmd = 'socrates "Split this feature across sub-agents"'
    draw.text((px + dollar_w, py), cmd, font=PROMPT_FONT, fill=TEXT)

    if show_cursor:
        cw = draw.textbbox((0, 0), cmd, font=PROMPT_FONT)[2]
        cx = px + dollar_w + cw + 4
        draw.rectangle((cx, py + 2, cx + 12, py + 24), fill=MINT)


def draw_terminal_frame(phase: int) -> Image.Image:
    """Compose a single demo frame.

    Phases:
        0  Opening -- prompt + cursor
        1  + Socratic Pass card
        2  + Action Plan card
        3  + Delegation Contract card
        4  + footer tagline (complete view)
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    _draw_terminal_chrome(draw)
    _draw_prompt(draw, show_cursor=(phase == 0))

    # Section cards
    sy = SECTIONS_TOP
    for idx, section in enumerate(SECTIONS):
        if phase >= idx + 1:
            sy = _draw_section_card(
                draw,
                section,
                x=CONTENT_LEFT,
                y=sy,
                width=CONTENT_W,
                max_bottom=CONTENT_SAFE_BOTTOM,
            )

    # Footer tagline (phase 4)
    if phase >= 4:
        draw.text((CONTENT_LEFT, FOOTER_Y), FOOTER_TAGLINE, font=FOOTER_FONT, fill=FOOTER_CLR)

    return img


# ---------------------------------------------------------------------------
# Demo GIF builder
# ---------------------------------------------------------------------------


def build_demo() -> None:
    """Build the animated demo GIF with phase-based section reveals."""
    # Phase durations (ms): opening, socratic, plan, delegation, complete
    durations = [1200, 1500, 1200, 1000, 2000]

    frames = [draw_terminal_frame(p) for p in range(5)]
    frames[0].save(
        GIF_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        disposal=2,
    )


# ---------------------------------------------------------------------------
# Social preview builder
# ---------------------------------------------------------------------------


def build_social_preview() -> None:
    """Build the 1280x640 social preview PNG."""
    sp_w, sp_h = 1280, 640
    img = Image.new("RGB", (sp_w, sp_h), BG)
    draw = ImageDraw.Draw(img)

    # Outer panel
    _rounded(draw, (40, 40, sp_w - 40, sp_h - 40), 36, PANEL)

    # -- Left: terminal card --------------------------------------------------
    tl, tt, tr, tb = 80, 100, 700, 540
    _rounded(draw, (tl, tt, tr, tb), 24, INNER_BG)

    # Title bar
    _rounded(draw, (tl, tt, tr, tt + 40), 24, TITLE_BAR_BG)
    draw.rectangle((tl, tt + 20, tr, tt + 40), fill=TITLE_BAR_BG)

    for i, color in enumerate(["#f87171", "#fbbf24", "#34d399"]):
        cx = tl + 22 + i * 18
        cy = tt + 20
        draw.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=color)
    draw.text((tl + 80, tt + 10), "socrates", font=_load_font(17), fill=CARD_TEXT)

    # Section cards inside left panel
    preview_sections: list[Section] = [
        {
            "header": "Socratic Pass",
            "lines": [
                ("Goal", "safest path before coding"),
                ("Risk", "what can fail or force rework?"),
                ("Approach", "why this over alternatives?"),
            ],
        },
        {
            "header": "Action Plan",
            "lines": [
                ("1.", "Clarify unknowns"),
                ("2.", "Execute the chosen path"),
            ],
        },
    ]
    sy = tt + 55
    for sec in preview_sections:
        sy = _draw_section_card(
            draw,
            sec,
            x=tl + 16,
            y=sy,
            width=tr - tl - 32,
            max_bottom=tb - 16,
        )

    # -- Right: description text -----------------------------------------------
    rx = 740
    draw.text((rx, 130), "Socrates", font=SOCIAL_TITLE_FONT, fill=CARD_TEXT)
    _draw_wrapped(
        draw,
        "Make agents think before they act.",
        x=rx,
        y=200,
        max_width=340,
        font=SOCIAL_BODY_FONT,
        fill=MINT,
    )
    _draw_wrapped(
        draw,
        "A concise Socratic self-Q&A for planning, non-trivial coding, and delegation.",
        x=rx,
        y=270,
        max_width=340,
        font=SOCIAL_SMALL_FONT,
        fill=TEXT,
    )
    _draw_wrapped(
        draw,
        "Default: one round. Escalate only when ambiguity remains.",
        x=rx,
        y=390,
        max_width=340,
        font=SOCIAL_SMALL_FONT,
        fill=ACCENT,
    )
    draw.text((rx, 480), "github.com/Hongyi3/", font=SOCIAL_TINY_FONT, fill=MUTED)
    draw.text((rx, 510), "socrates-skill-for-openclaw", font=SOCIAL_TINY_FONT, fill=MUTED)

    img.save(SOCIAL_PATH)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_demo()
    build_social_preview()
    print(f"Wrote {GIF_PATH.relative_to(ROOT)}")
    print(f"Wrote {SOCIAL_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
