"""Consistency checks for the printable PDF book manifest."""

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PDF_TOOL_DIR = REPO_ROOT / "tools" / "pdf"
TUTORIALS_DIR = REPO_ROOT / "teachopencadd" / "教程"


def _tutorial_ids():
    return sorted(
        path.name[:4]
        for path in TUTORIALS_DIR.glob("T*")
        if path.is_dir()
        and path.name[:4] != "T000"
        and (
            (path / "talktorial_zh.ipynb").is_file()
            or (path / "talktorial.ipynb").is_file()
        )
    )


def _volume_blocks():
    manifest = (PDF_TOOL_DIR / "books.yml").read_text(encoding="utf-8")
    return re.split(r"(?m)^  - id: ", manifest)[1:]


def test_pdf_manifest_covers_every_tutorial_once():
    blocks = _volume_blocks()
    chapter_ids = []
    for block in blocks:
        chapter_ids.extend(re.findall(r"(?m)^      - (T\d{3})$", block))

    assert len(blocks) == 4
    assert len(chapter_ids) == len(set(chapter_ids))
    assert sorted(chapter_ids) == _tutorial_ids()


def test_pdf_manifest_volume_ids_and_filenames_are_unique():
    blocks = _volume_blocks()
    volume_ids = [re.match(r"(\S+)", block).group(1) for block in blocks]
    filenames = [
        re.search(r"(?m)^    filename: (.+)$", block).group(1).strip()
        for block in blocks
    ]

    assert len(volume_ids) == len(set(volume_ids))
    assert len(filenames) == len(set(filenames))
    assert all(filename.endswith(".pdf") for filename in filenames)


def test_pdf_manifest_has_cover_art():
    blocks = _volume_blocks()
    numbers = []
    accents = []
    for block in blocks:
        assert re.search(r"(?m)^    cover:$", block)
        number = re.search(r'(?m)^      number: "(\d{2})"$', block)
        art = re.search(r"(?m)^      art: (.+)$", block)
        accent = re.search(r'(?m)^      accent: "(#[0-9A-Fa-f]{6})"$', block)
        assert number and art and accent
        numbers.append(number.group(1))
        accents.append(accent.group(1))
        art_path = REPO_ROOT / art.group(1).strip()
        assert art_path.is_file(), art_path
        assert art_path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg"}

    assert numbers == ["01", "02", "03", "04"]
    assert len(accents) == len(set(accents))


def test_pdf_builder_has_expected_components():
    assert (PDF_TOOL_DIR / "build.py").is_file()
    css = (PDF_TOOL_DIR / "book.css").read_text(encoding="utf-8")
    assert "@page" in css
    assert "__BOOK_HEADER__" in css
    assert "#book-cover" in css
