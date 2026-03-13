#!/usr/bin/env python3

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
GIF_PATH = ASSETS / "demo.gif"
SOCIAL_PATH = ASSETS / "social-preview.png"

WIDTH = 1200
HEIGHT = 720
BG = "#062925"
PANEL = "#0b3b35"
MINT = "#99f6e4"
CARD = "#e6fffa"
TEXT = "#dffcf7"
MUTED = "#83d8cc"
ACCENT = "#14b8a6"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/System/Library/Fonts/SFNSMono.ttf",
        "/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Supplemental/Menlo.ttc",
        "/System/Library/Fonts/Supplemental/Courier New Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Courier New.ttf",
    ]
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


TITLE_FONT = load_font(42, bold=True)
BODY_FONT = load_font(24)
SMALL_FONT = load_font(20)
TINY_FONT = load_font(18)


def rounded(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], radius: int, fill: str, outline: str | None = None) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline)


def draw_wrapped(
    draw: ImageDraw.ImageDraw,
    text: str,
    *,
    x: int,
    y: int,
    max_width: int,
    font: ImageFont.FreeTypeFont,
    fill: str,
    line_gap: int = 10,
) -> int:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        width = draw.textbbox((0, 0), candidate, font=font)[2]
        if width <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)

    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        height = draw.textbbox((0, 0), line, font=font)[3]
        y += height + line_gap
    return y


def draw_terminal(lines: list[str], highlight: int) -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    rounded(draw, (70, 60, WIDTH - 70, HEIGHT - 60), 32, PANEL)
    rounded(draw, (90, 100, WIDTH - 90, HEIGHT - 110), 24, "#072f2a")
    rounded(draw, (90, 100, WIDTH - 90, 150), 24, "#115e59")
    draw.text((130, 113), "socrates-demo", font=SMALL_FONT, fill=CARD)
    for idx, color in enumerate(["#f87171", "#fbbf24", "#34d399"]):
        x = 108 + idx * 20
        draw.ellipse((x, 118, x + 12, 130), fill=color)

    draw.text((130, 180), "User:", font=BODY_FONT, fill=MINT)
    draw.text(
        (220, 180),
        "Use $socrates before splitting this feature across sub-agents.",
        font=BODY_FONT,
        fill=TEXT,
    )

    y = 250
    for idx, line in enumerate(lines):
        fill = CARD if idx <= highlight else MUTED
        draw.text((130, y), line, font=BODY_FONT, fill=fill)
        y += 54

    draw.text((130, HEIGHT - 145), "Default: one round. Escalate only when risk stays unresolved.", font=SMALL_FONT, fill=ACCENT)
    draw.text((130, HEIGHT - 105), "Socratic Pass -> Action Plan -> Delegation Contract", font=SMALL_FONT, fill=MUTED)
    return image


def build_demo() -> None:
    lines = [
        "Socratic Pass",
        "Round 1",
        "- Goal: align frontend and backend work without contract drift.",
        "- Risk: mismatched payload assumptions between child agents.",
        "- Approach: define the shared contract before delegation.",
        "Action Plan",
        "1. Lock the shared interface.",
        "2. Delegate with the same constraints and deliverable format.",
        "Delegation Contract",
        "- Goal / done criteria / constraints / deliverable",
    ]
    frames = []
    for highlight in range(len(lines)):
        frames.append(draw_terminal(lines, highlight))
    frames[0].save(
        GIF_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=[280] * len(frames),
        loop=0,
        disposal=2,
    )


def build_social_preview() -> None:
    image = Image.new("RGB", (1280, 640), BG)
    draw = ImageDraw.Draw(image)
    rounded(draw, (50, 50, 1230, 590), 40, PANEL)
    rounded(draw, (90, 110, 730, 520), 30, "#072f2a")
    rounded(draw, (90, 110, 730, 170), 30, "#115e59")
    draw.text((130, 126), "socrates", font=SMALL_FONT, fill=CARD)
    draw.text((820, 150), "Socrates", font=TITLE_FONT, fill=CARD)
    y = draw_wrapped(
        draw,
        "Make agents think before they act.",
        x=820,
        y=215,
        max_width=330,
        font=BODY_FONT,
        fill=MINT,
        line_gap=8,
    )
    y = draw_wrapped(
        draw,
        "A concise Socratic self-Q&A for planning, non-trivial coding, and delegation.",
        x=820,
        y=y + 22,
        max_width=340,
        font=SMALL_FONT,
        fill=TEXT,
        line_gap=8,
    )
    y = draw_wrapped(
        draw,
        "Default: one round",
        x=820,
        y=y + 28,
        max_width=340,
        font=SMALL_FONT,
        fill=ACCENT,
        line_gap=8,
    )
    y = draw_wrapped(
        draw,
        "Escalate only when ambiguity remains",
        x=820,
        y=y + 8,
        max_width=340,
        font=SMALL_FONT,
        fill=ACCENT,
        line_gap=8,
    )
    draw.text((820, y + 30), "github.com/Hongyi3/", font=TINY_FONT, fill=MUTED)
    draw.text((820, y + 62), "socrates-skill-for-openclaw", font=TINY_FONT, fill=MUTED)

    lines = [
        "Socratic Pass",
        "- Goal: choose the safest path before coding.",
        "- Risks: what can fail or force rework?",
        "- Approach: why this path over alternatives?",
        "Action Plan",
        "1. Clarify unknowns.",
        "2. Execute the chosen path.",
    ]
    y = 210
    for line in lines:
        draw.text((130, y), line, font=SMALL_FONT, fill=TEXT)
        y += 44

    image.save(SOCIAL_PATH)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    build_demo()
    build_social_preview()
    print(f"Wrote {GIF_PATH.relative_to(ROOT)}")
    print(f"Wrote {SOCIAL_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
