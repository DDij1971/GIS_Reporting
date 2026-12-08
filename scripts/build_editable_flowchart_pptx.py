from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "presentations" / "Solution_Overzicht_Stroomschema_NL_Editable.pptx"


def add_box(slide, left, top, width, height, title, subtitle, fill_rgb, line_rgb):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*fill_rgb)
    shape.line.color.rgb = RGBColor(*line_rgb)
    shape.line.width = Pt(2)

    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = title
    p1.alignment = PP_ALIGN.CENTER
    p1.font.size = Pt(20)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(31, 44, 64)

    p2 = tf.add_paragraph()
    p2.text = subtitle
    p2.alignment = PP_ALIGN.CENTER
    p2.font.size = Pt(14)
    p2.font.color.rgb = RGBColor(46, 63, 90)

    return shape


def connect(slide, x1, y1, x2, y2, rgb=(45, 70, 105)):
    connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    connector.line.color.rgb = RGBColor(*rgb)
    connector.line.width = Pt(2.5)
    connector.line.end_arrowhead = True


def build() -> None:
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    title = slide.shapes.add_textbox(Inches(0.35), Inches(0.15), Inches(12.8), Inches(0.8))
    title_tf = title.text_frame
    title_tf.text = "Report GIS - Bewerkbaar stroomschema"
    title_tf.paragraphs[0].font.size = Pt(36)
    title_tf.paragraphs[0].font.bold = True
    title_tf.paragraphs[0].font.color.rgb = RGBColor(27, 45, 74)

    box_w = Inches(2.2)
    box_h = Inches(1.25)
    y = Inches(1.5)

    b1 = add_box(slide, Inches(0.35), y, box_w, box_h, "FME Workspace", "Features + attributen", (223, 234, 254), (111, 149, 206))
    b2 = add_box(slide, Inches(2.85), y, box_w, box_h, "Report_GIS.py", "PythonCaller wrapper", (230, 244, 232), (108, 157, 118))
    b3 = add_box(slide, Inches(5.35), y, box_w, box_h, "fme_adapter", "FeatureProcessor", (255, 239, 211), (202, 152, 64))
    b4 = add_box(slide, Inches(7.85), y, box_w, box_h, "renderer", "Render pipeline", (249, 227, 236), (176, 103, 133))
    b5 = add_box(slide, Inches(10.35), y, box_w, box_h, "DOCX", "docxtpl output", (236, 232, 255), (127, 120, 209))

    connect(slide, b1.left + b1.width, b1.top + b1.height // 2, b2.left, b2.top + b2.height // 2)
    connect(slide, b2.left + b2.width, b2.top + b2.height // 2, b3.left, b3.top + b3.height // 2)
    connect(slide, b3.left + b3.width, b3.top + b3.height // 2, b4.left, b4.top + b4.height // 2)
    connect(slide, b4.left + b4.width, b4.top + b4.height // 2, b5.left, b5.top + b5.height // 2)

    m1 = add_box(slide, Inches(5.35), Inches(3.2), Inches(1.8), Inches(1.0), "filters.py", "Templatefilters", (248, 242, 231), (184, 146, 77))
    m2 = add_box(slide, Inches(7.3), Inches(3.2), Inches(1.8), Inches(1.0), "images.py", "Afbeelding", (248, 242, 231), (184, 146, 77))
    m3 = add_box(slide, Inches(9.25), Inches(3.2), Inches(1.8), Inches(1.0), "output_paths.py", "Paden", (248, 242, 231), (184, 146, 77))
    m4 = add_box(slide, Inches(11.2), Inches(3.2), Inches(1.8), Inches(1.0), "conversion.py", "DOCX naar PDF", (248, 242, 231), (184, 146, 77))

    connect(slide, b3.left + b3.width // 2, b3.top + b3.height, m1.left + m1.width // 2, m1.top, rgb=(140, 108, 53))
    connect(slide, b4.left + b4.width // 2, b4.top + b4.height, m2.left + m2.width // 2, m2.top, rgb=(140, 108, 53))
    connect(slide, b4.left + b4.width // 2 + Inches(1.0), b4.top + b4.height, m3.left + m3.width // 2, m3.top, rgb=(140, 108, 53))
    connect(slide, b5.left + b5.width // 2, b5.top + b5.height, m4.left + m4.width // 2, m4.top, rgb=(140, 108, 53))

    contract = add_box(
        slide,
        Inches(0.35),
        Inches(4.7),
        Inches(6.2),
        Inches(1.2),
        "Invoercontract",
        "template_file | output_file | context | staticMap.*",
        (220, 244, 241),
        (63, 159, 151),
    )
    result = add_box(
        slide,
        Inches(6.95),
        Inches(4.7),
        Inches(6.0),
        Inches(1.2),
        "Resultaat",
        "render_status | docx_path | pdf_path | render_error_*",
        (223, 239, 230),
        (79, 150, 109),
    )

    connect(slide, contract.left + contract.width, contract.top + contract.height // 2, b3.left, b3.top + b3.height // 2, rgb=(49, 130, 120))
    connect(slide, m4.left + m4.width // 2, m4.top + m4.height, result.left + result.width // 2, result.top, rgb=(74, 138, 95))

    foot = slide.shapes.add_textbox(Inches(0.35), Inches(6.45), Inches(12.6), Inches(0.4))
    foot_tf = foot.text_frame
    foot_tf.text = "Foutstrategie: UndefinedError apart; overige fouten als type + message + traceback."
    foot_tf.paragraphs[0].font.size = Pt(13)
    foot_tf.paragraphs[0].font.color.rgb = RGBColor(58, 76, 104)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_PATH)


if __name__ == "__main__":
    build()
