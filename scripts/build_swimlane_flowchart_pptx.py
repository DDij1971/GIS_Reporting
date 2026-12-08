from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "presentations" / "Solution_Overzicht_Swimlane_NL_Editable.pptx"


def add_lane(slide, left, top, width, height, title, fill_rgb, line_rgb):
    lane = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    lane.fill.solid()
    lane.fill.fore_color.rgb = RGBColor(*fill_rgb)
    lane.line.color.rgb = RGBColor(*line_rgb)
    lane.line.width = Pt(1.75)

    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Inches(0.35))
    header.fill.solid()
    header.fill.fore_color.rgb = RGBColor(*line_rgb)
    header.line.color.rgb = RGBColor(*line_rgb)
    header.line.width = Pt(0)
    tf = header.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.LEFT


def add_box(slide, left, top, width, height, title, subtitle, fill_rgb, line_rgb):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(*fill_rgb)
    shape.line.color.rgb = RGBColor(*line_rgb)
    shape.line.width = Pt(1.75)

    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = title
    p1.alignment = PP_ALIGN.CENTER
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(31, 44, 64)

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(11)
        p2.font.color.rgb = RGBColor(49, 66, 94)

    return shape


def connect(slide, x1, y1, x2, y2, rgb=(51, 72, 110)):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    conn.line.color.rgb = RGBColor(*rgb)
    conn.line.width = Pt(2)
    conn.line.end_arrowhead = True


def build() -> None:
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    title_box = slide.shapes.add_textbox(Inches(0.2), Inches(0.05), Inches(13.0), Inches(0.5))
    title_tf = title_box.text_frame
    title_tf.text = "Report GIS - Swimlane stroomschema (bewerkbaar)"
    title_tf.paragraphs[0].font.size = Pt(24)
    title_tf.paragraphs[0].font.bold = True
    title_tf.paragraphs[0].font.color.rgb = RGBColor(28, 44, 72)

    lane_left = Inches(0.2)
    lane_width = Inches(12.9)
    lane_height = Inches(1.4)

    add_lane(slide, lane_left, Inches(0.7), lane_width, lane_height, "Business", (245, 251, 255), (113, 154, 204))
    add_lane(slide, lane_left, Inches(2.2), lane_width, lane_height, "FME", (241, 250, 243), (110, 165, 121))
    add_lane(slide, lane_left, Inches(3.7), lane_width, lane_height, "Python Reporting Library", (255, 248, 236), (206, 154, 73))
    add_lane(slide, lane_left, Inches(5.2), lane_width, lane_height, "Output", (243, 241, 255), (133, 121, 206))

    b_need = add_box(slide, Inches(0.6), Inches(1.1), Inches(2.3), Inches(0.7), "Rapportbehoefte", "Template + context", (226, 239, 255), (111, 149, 206))

    b_fme = add_box(slide, Inches(3.2), Inches(2.55), Inches(2.1), Inches(0.75), "FME Workspace", "Features + attributen", (225, 241, 229), (110, 165, 121))
    b_caller = add_box(slide, Inches(5.6), Inches(2.55), Inches(2.1), Inches(0.75), "Report_GIS.py", "PythonCaller", (225, 241, 229), (110, 165, 121))

    b_adapter = add_box(slide, Inches(8.1), Inches(4.05), Inches(2.1), Inches(0.75), "fme_adapter", "Feature mapping", (255, 239, 211), (202, 152, 64))
    b_renderer = add_box(slide, Inches(10.5), Inches(4.05), Inches(2.1), Inches(0.75), "renderer", "Render pipeline", (255, 239, 211), (202, 152, 64))
    b_filters = add_box(slide, Inches(7.7), Inches(4.95), Inches(1.5), Inches(0.55), "filters.py", "", (248, 242, 231), (184, 146, 77))
    b_images = add_box(slide, Inches(9.4), Inches(4.95), Inches(1.5), Inches(0.55), "images.py", "", (248, 242, 231), (184, 146, 77))
    b_paths = add_box(slide, Inches(11.1), Inches(4.95), Inches(1.5), Inches(0.55), "output_paths.py", "", (248, 242, 231), (184, 146, 77))

    b_docx = add_box(slide, Inches(1.2), Inches(5.55), Inches(2.0), Inches(0.75), "DOCX output", "", (236, 232, 255), (127, 120, 209))
    b_pdf = add_box(slide, Inches(3.5), Inches(5.55), Inches(2.0), Inches(0.75), "PDF output", "", (236, 232, 255), (127, 120, 209))
    b_result = add_box(slide, Inches(5.8), Inches(5.55), Inches(4.9), Inches(0.75), "Resultaat op feature", "status + paden + foutinfo", (221, 239, 228), (89, 152, 110))

    connect(slide, b_need.left + b_need.width, b_need.top + b_need.height // 2, b_fme.left, b_fme.top + b_fme.height // 2, rgb=(78, 118, 170))
    connect(slide, b_fme.left + b_fme.width, b_fme.top + b_fme.height // 2, b_caller.left, b_caller.top + b_caller.height // 2, rgb=(78, 128, 96))
    connect(slide, b_caller.left + b_caller.width, b_caller.top + b_caller.height // 2, b_adapter.left, b_adapter.top + b_adapter.height // 2, rgb=(147, 112, 52))
    connect(slide, b_adapter.left + b_adapter.width, b_adapter.top + b_adapter.height // 2, b_renderer.left, b_renderer.top + b_renderer.height // 2, rgb=(147, 112, 52))

    connect(slide, b_adapter.left + b_adapter.width // 2, b_adapter.top + b_adapter.height, b_filters.left + b_filters.width // 2, b_filters.top, rgb=(147, 112, 52))
    connect(slide, b_renderer.left + b_renderer.width // 2 - Inches(0.3), b_renderer.top + b_renderer.height, b_images.left + b_images.width // 2, b_images.top, rgb=(147, 112, 52))
    connect(slide, b_renderer.left + b_renderer.width // 2 + Inches(0.3), b_renderer.top + b_renderer.height, b_paths.left + b_paths.width // 2, b_paths.top, rgb=(147, 112, 52))

    connect(slide, b_renderer.left, b_renderer.top + b_renderer.height // 2, b_docx.left + b_docx.width, b_docx.top + b_docx.height // 2, rgb=(101, 90, 163))
    connect(slide, b_docx.left + b_docx.width, b_docx.top + b_docx.height // 2, b_pdf.left, b_pdf.top + b_pdf.height // 2, rgb=(101, 90, 163))
    connect(slide, b_pdf.left + b_pdf.width, b_pdf.top + b_pdf.height // 2, b_result.left, b_result.top + b_result.height // 2, rgb=(78, 141, 98))

    note = slide.shapes.add_textbox(Inches(0.2), Inches(6.75), Inches(12.9), Inches(0.3))
    note_tf = note.text_frame
    note_tf.text = "Foutstrategie: UndefinedError apart; overige fouten als type + message + traceback."
    note_tf.paragraphs[0].font.size = Pt(11)
    note_tf.paragraphs[0].font.color.rgb = RGBColor(62, 82, 112)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_PATH)


if __name__ == "__main__":
    build()
