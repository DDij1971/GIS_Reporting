from __future__ import annotations

from pathlib import Path

from pptx import Presentation


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "presentations"


def add_title_slide(prs: Presentation, title: str, subtitle: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle


def add_bullet_slide(prs: Presentation, title: str, bullets: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title

    tf = slide.shapes.placeholders[1].text_frame
    tf.clear()
    tf.word_wrap = True

    for idx, bullet in enumerate(bullets):
        paragraph = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        paragraph.text = bullet
        paragraph.level = 0


def build_ict_manager_presentation(path: Path) -> None:
    prs = Presentation()

    add_title_slide(
        prs,
        "Reporting Module Overzicht",
        "ICT-manager presentatie - FME en Python reporting library",
    )

    add_bullet_slide(
        prs,
        "Doel en waarde",
        [
            "Automatische rapportgeneratie per feature",
            "Output in DOCX en PDF",
            "Stabiele FME-koppeling met uitbreidbare Python library",
        ],
    )

    add_bullet_slide(
        prs,
        "End-to-end flow",
        [
            "Databronnen -> FME workspace -> context en attributen",
            "PythonCaller adapter -> report_gis library",
            "Jinja2/docxtpl rendert DOCX, dxpdf converteert naar PDF",
            "Status en outputpaden terug naar FME feature",
        ],
    )

    add_bullet_slide(
        prs,
        "Componentrollen",
        [
            "FME: data-acquisitie, contextopbouw, orchestration",
            "Adapter: input/output contract en foutmapping",
            "report_gis: filters, image verwerking, render pipeline",
            "Jinja2/docxtpl/Pillow/dxpdf: rendering, media, conversie",
        ],
    )

    add_bullet_slide(
        prs,
        "Beheer en risico",
        [
            "Wijzigingen primair in librarymodules, adapter blijft stabiel",
            "Smoke tests en FME-checklist beperken regressierisico",
            "Operationele runbook ondersteunt troubleshooting",
        ],
    )

    prs.save(path)


def build_end_user_presentation(path: Path) -> None:
    prs = Presentation()

    add_title_slide(
        prs,
        "Korte uitleg reporting module",
        "Voor technisch onderlegde gebruikers",
    )

    add_bullet_slide(
        prs,
        "Wat doet de module",
        [
            "Genereert automatisch rapporten per feature",
            "Levert altijd DOCX en PDF output",
            "Gebruikt template + context als invoer",
        ],
    )

    add_bullet_slide(
        prs,
        "Benodigde input",
        [
            "Geldig templatebestand",
            "Correcte contextwaarden",
            "Optioneel static map en attachments",
        ],
    )

    add_bullet_slide(
        prs,
        "Resultaat en foutuitleg",
        [
            "Controleer render_status en render_result",
            "UndefinedError betekent missende templatevariabele",
            "Bestandspad of conversieproblemen geven expliciete foutmelding",
        ],
    )

    add_bullet_slide(
        prs,
        "Wanneer escaleren",
        [
            "Herhaalbare fouten op meerdere features",
            "Templatewijzigingen met ontbrekende contextvelden",
            "Nieuwe rapportbehoeften of performanceproblemen",
        ],
    )

    prs.save(path)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    build_ict_manager_presentation(OUT_DIR / "ICT_Manager_Presentation_NL.pptx")
    build_end_user_presentation(OUT_DIR / "End_User_Presentation_NL.pptx")


if __name__ == "__main__":
    main()
