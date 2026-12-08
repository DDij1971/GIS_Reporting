from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "presentations"
PNG_PATH = OUT_DIR / "Solution_Overzicht_Schema_NL.png"
PPTX_PATH = OUT_DIR / "Solution_Overzicht_Schema_NL.pptx"


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    font_candidates = [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    if bold:
        font_candidates.insert(0, "C:/Windows/Fonts/segoeuib.ttf")
        font_candidates.insert(1, "C:/Windows/Fonts/arialbd.ttf")

    for candidate in font_candidates:
        try:
            return ImageFont.truetype(candidate, size=size)
        except OSError:
            continue

    return ImageFont.load_default()


def _draw_rounded_box(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    title: str,
    subtitle: str,
    fill: tuple[int, int, int],
    outline: tuple[int, int, int],
) -> None:
    draw.rounded_rectangle(box, radius=18, fill=fill, outline=outline, width=3)
    title_font = _load_font(30, bold=True)
    subtitle_font = _load_font(22)

    x1, y1, x2, y2 = box
    title_box = draw.textbbox((0, 0), title, font=title_font)
    subtitle_box = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    title_w = title_box[2] - title_box[0]
    subtitle_w = subtitle_box[2] - subtitle_box[0]
    content_h = (title_box[3] - title_box[1]) + (subtitle_box[3] - subtitle_box[1]) + 14

    title_x = x1 + ((x2 - x1) - title_w) // 2
    start_y = y1 + ((y2 - y1) - content_h) // 2
    subtitle_x = x1 + ((x2 - x1) - subtitle_w) // 2

    draw.text((title_x, start_y), title, font=title_font, fill=(22, 30, 44))
    draw.text((subtitle_x, start_y + 44), subtitle, font=subtitle_font, fill=(32, 45, 65))


def _arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int], color: tuple[int, int, int]) -> None:
    draw.line([start, end], fill=color, width=6)
    ex, ey = end
    sx, sy = start
    if abs(ex - sx) >= abs(ey - sy):
        direction = 1 if ex > sx else -1
        points = [(ex, ey), (ex - 18 * direction, ey - 10), (ex - 18 * direction, ey + 10)]
    else:
        direction = 1 if ey > sy else -1
        points = [(ex, ey), (ex - 10, ey - 18 * direction), (ex + 10, ey - 18 * direction)]
    draw.polygon(points, fill=color)


def build_png(path: Path) -> None:
    image = Image.new("RGB", (2300, 1320), (245, 248, 253))
    draw = ImageDraw.Draw(image)

    title_font = _load_font(54, bold=True)
    subtitle_font = _load_font(26)
    draw.text((80, 52), "Report GIS - Schematische Overzicht", font=title_font, fill=(24, 37, 58))
    draw.text(
        (82, 124),
        "Van FME feature-input naar DOCX/PDF output met foutafhandeling",
        font=subtitle_font,
        fill=(52, 70, 96),
    )

    boxes = {
        "fme": (80, 260, 440, 430),
        "caller": (520, 260, 900, 430),
        "adapter": (980, 260, 1400, 430),
        "renderer": (1480, 260, 1900, 430),
        "docx": (1980, 260, 2220, 430),
        "filters": (980, 560, 1240, 700),
        "images": (1280, 560, 1540, 700),
        "paths": (1580, 560, 1840, 700),
        "convert": (1880, 560, 2220, 700),
        "result": (1540, 890, 2220, 1110),
        "template": (520, 890, 1440, 1110),
    }

    _draw_rounded_box(draw, boxes["fme"], "FME Workspace", "Features + attributen", (225, 238, 255), (110, 142, 197))
    _draw_rounded_box(draw, boxes["caller"], "Report_GIS.py", "PythonCaller wrapper", (231, 245, 231), (104, 151, 110))
    _draw_rounded_box(draw, boxes["adapter"], "fme_adapter", "FeatureProcessor", (254, 242, 217), (197, 149, 62))
    _draw_rounded_box(draw, boxes["renderer"], "renderer", "Render-pipeline", (251, 233, 239), (178, 101, 130))
    _draw_rounded_box(draw, boxes["docx"], "DOCX", "docxtpl output", (236, 234, 255), (124, 114, 198))

    _draw_rounded_box(draw, boxes["filters"], "filters.py", "Templatefilters", (250, 246, 237), (194, 166, 112))
    _draw_rounded_box(draw, boxes["images"], "images.py", "Afbeelding rotatie", (250, 246, 237), (194, 166, 112))
    _draw_rounded_box(draw, boxes["paths"], "output_paths.py", "Paden en placeholders", (250, 246, 237), (194, 166, 112))
    _draw_rounded_box(draw, boxes["convert"], "conversion.py", "DOCX -> PDF", (250, 246, 237), (194, 166, 112))

    _draw_rounded_box(
        draw,
        boxes["template"],
        "Invoercontract",
        "template_file | output_file | context | staticMap.*",
        (220, 244, 241),
        (63, 154, 145),
    )
    _draw_rounded_box(
        draw,
        boxes["result"],
        "Resultaat naar feature",
        "render_status | docx_path | pdf_path | render_error_*",
        (223, 239, 230),
        (78, 148, 106),
    )

    arrow_color = (43, 61, 88)
    _arrow(draw, (440, 345), (520, 345), arrow_color)
    _arrow(draw, (900, 345), (980, 345), arrow_color)
    _arrow(draw, (1400, 345), (1480, 345), arrow_color)
    _arrow(draw, (1900, 345), (1980, 345), arrow_color)

    _arrow(draw, (1105, 430), (1105, 560), (128, 99, 45))
    _arrow(draw, (1410, 430), (1410, 560), (128, 99, 45))
    _arrow(draw, (1710, 430), (1710, 560), (128, 99, 45))
    _arrow(draw, (2060, 430), (2060, 560), (128, 99, 45))

    _arrow(draw, (980, 990), (920, 430), (37, 124, 115))
    _arrow(draw, (1890, 700), (1890, 890), (71, 130, 88))
    _arrow(draw, (2100, 430), (2100, 890), (71, 130, 88))

    note_font = _load_font(22)
    draw.text(
        (80, 1200),
        "Foutstrategie: UndefinedError apart afgehandeld; overige fouten als type + message + traceback.",
        font=note_font,
        fill=(53, 71, 98),
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def build_pptx(image_path: Path, pptx_path: Path) -> None:
    prs = Presentation()

    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = "Report GIS - Schematische Uitleg"
    title_slide.placeholders[1].text = "Architectuur, flow en resultaatcontract"

    schema_slide = prs.slides.add_slide(prs.slide_layouts[5])
    schema_slide.shapes.title.text = "Overzicht componenten en datastroom"
    schema_slide.shapes.add_picture(str(image_path), Inches(0.35), Inches(1.0), width=Inches(12.6))

    flow_slide = prs.slides.add_slide(prs.slide_layouts[1])
    flow_slide.shapes.title.text = "Stroomschema in stappen"
    text_frame = flow_slide.shapes.placeholders[1].text_frame
    text_frame.clear()

    steps = [
        "1. FME levert feature-waarden en context aan Report_GIS.py",
        "2. fme_adapter vertaalt FME-attributen naar renderer-input",
        "3. renderer combineert template, filters en image-verwerking",
        "4. docxtpl rendert DOCX; conversion.py maakt PDF",
        "5. Resultaat en eventuele foutinfo gaan terug naar de feature",
    ]
    for idx, step in enumerate(steps):
        paragraph = text_frame.paragraphs[0] if idx == 0 else text_frame.add_paragraph()
        paragraph.text = step
        paragraph.level = 0
        paragraph.font.size = Pt(24)

    pptx_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(pptx_path)


def main() -> None:
    build_png(PNG_PATH)
    build_pptx(PNG_PATH, PPTX_PATH)


if __name__ == "__main__":
    main()