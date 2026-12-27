#!/usr/bin/env python3
"""Build HTML-printed PDF books for 动手学CADD.

The pipeline mirrors the Happy-LLM PDF export approach:

    Sphinx singlehtml  ->  print-only HTML book  ->  Chromium PDF

Each volume is rendered from the existing Jupyter notebooks with nbsphinx.
Saved notebook outputs are used (``nbsphinx_execute = "never"``), so the
book build does not execute the tutorials or call the data services used
by the notebooks.  Rendering still fetches MathJax from its CDN and a few
external image URLs (see tools/pdf/README.md).

Usage:

    python tools/pdf/build.py --volume kinase-similarity
    python tools/pdf/build.py --all

The generated PDF lives under ``build/pdf/<volume-id>/``.
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import pymupdf
import yaml
from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[2]
PDF_DIR = Path(__file__).resolve().parent
BUILD_ROOT = ROOT / "build" / "pdf"
TUTORIAL_ROOT = ROOT / "teachopencadd" / "教程"
MANIFEST_PATH = PDF_DIR / "books.yml"
CSS_PATH = PDF_DIR / "book.css"
COVER_ART_MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
}

CSS_HEADER_TOKEN = "__BOOK_HEADER__"
BOOK_PREFIX_SEPARATOR = "--"


def find_tutorials() -> dict[str, Path]:
    """Return tutorial ID -> notebook path, excluding the T000 template."""
    tutorials = {}
    for folder in sorted(TUTORIAL_ROOT.glob("T*")):
        tid = folder.name[:4]
        if tid == "T000":
            continue
        candidates = [folder / "talktorial_zh.ipynb", folder / "talktorial.ipynb"]
        notebook = next((candidate for candidate in candidates if candidate.exists()), None)
        if notebook is None:
            continue
        if tid in tutorials:
            raise RuntimeError(f"Duplicate tutorial id: {tid}")
        tutorials[tid] = notebook
    return tutorials


def load_manifest() -> dict:
    with MANIFEST_PATH.open(encoding="utf-8") as handle:
        manifest = yaml.safe_load(handle)

    tutorials = find_tutorials()
    volumes = manifest.get("volumes") or []
    if not volumes:
        raise ValueError("Manifest has no volumes")
    seen = []
    for volume in volumes:
        for field in ("id", "title", "filename", "chapters"):
            if not volume.get(field):
                raise ValueError(f"Manifest volume is missing {field}: {volume}")
        seen.extend(volume["chapters"])

    for field in ("id", "filename"):
        values = [volume[field] for volume in volumes]
        repeated = [value for value, count in Counter(values).items() if count > 1]
        if repeated:
            raise ValueError(f"Duplicate volume {field}: {repeated}")

    for index, volume in enumerate(volumes, start=1):
        cover = volume.get("cover")
        if not isinstance(cover, dict):
            raise ValueError(f"Manifest volume {volume['id']} is missing cover metadata")
        for field in (
            "number",
            "title",
            "english",
            "accent",
            "soft",
            "art",
            "art_alt",
            "caption",
            "art_height",
        ):
            if cover.get(field) in (None, ""):
                raise ValueError(
                    f"Manifest volume {volume['id']} cover is missing {field}"
                )
        if str(cover["number"]) != f"{index:02d}":
            raise ValueError(
                f"Manifest volume {volume['id']} cover number should be {index:02d}"
            )
        if not (ROOT / cover["art"]).is_file():
            raise ValueError(
                f"Manifest volume {volume['id']} cover art not found: {cover['art']}"
            )

    duplicates = [tid for tid, count in Counter(seen).items() if count > 1]
    missing = sorted(set(tutorials) - set(seen))
    unknown = sorted(set(seen) - set(tutorials))
    if duplicates or missing or unknown:
        raise ValueError(
            "Manifest and tutorial folders differ: "
            f"duplicates={duplicates}, missing={missing}, unknown={unknown}"
        )
    return manifest


def select_volumes(manifest: dict, ids: list[str]) -> list[dict]:
    by_id = {volume["id"]: volume for volume in manifest["volumes"]}
    unknown = [volume_id for volume_id in ids if volume_id not in by_id]
    if unknown:
        raise ValueError(
            f"Unknown volume(s): {', '.join(unknown)}. "
            f"Available: {', '.join(by_id)}"
        )
    return [by_id[volume_id] for volume_id in ids]


def write_sphinx_source(
    manifest: dict,
    volume: dict,
    tutorials: dict[str, Path],
    workdir: Path,
) -> Path:
    """Create a minimal Sphinx source tree containing one volume."""
    src = workdir / "src"
    if src.exists():
        shutil.rmtree(src)
    src.mkdir(parents=True)

    chapters = volume["chapters"]
    title = f"{manifest['book_title']} · {volume['title']}"
    index = "\n".join(
        [
            title,
            "=" * max(20, len(title) * 2),
            "",
            ".. toctree::",
            "   :hidden:",
            "",
            *[f"   {chapter}" for chapter in chapters],
            "",
        ]
    )
    (src / "index.rst").write_text(index, encoding="utf-8")

    conf = "\n".join(
        [
            "# Generated by tools/pdf/build.py. Do not edit.",
            f"project = {manifest['book_title']!r}",
            "author = 'Volkamer Lab / ByteTora'",
            "language = 'zh_CN'",
            "root_doc = 'index'",
            "extensions = [",
            "    'sphinx.ext.mathjax',",
            "    'IPython.sphinxext.ipython_console_highlighting',",
            "    'nbsphinx',",
            "    'nbsphinx_link',",
            "]",
            "nbsphinx_execute = 'never'",
            "nbsphinx_codecell_lexer = 'python'",
            "highlight_language = 'none'",
            "html_theme = 'basic'",
            "html_show_sourcelink = False",
            "html_show_sphinx = False",
            "html_show_copyright = False",
            "html_title = '动手学CADD'",
            "exclude_patterns = ['_build']",
            "",
        ]
    )
    (src / "conf.py").write_text(conf, encoding="utf-8")

    media_destinations = {}
    for chapter in chapters:
        notebook = tutorials[chapter]
        nblink = {
            "path": os.path.relpath(notebook, src),
            "extra-media": [],
        }
        images = notebook.parent / "images"
        if images.exists():
            nblink["extra-media"].append(os.path.relpath(images, src))
            for media_file in images.rglob("*"):
                if not media_file.is_file():
                    continue
                if media_file.suffix.lower() not in {
                    ".png",
                    ".jpg",
                    ".jpeg",
                    ".gif",
                    ".webp",
                    ".svg",
                }:
                    continue
                destination = media_file.relative_to(notebook.parent)
                previous = media_destinations.get(destination)
                if previous is not None and previous.read_bytes() != media_file.read_bytes():
                    raise RuntimeError(
                        f"Extra-media collision with different content: {destination} "
                        f"({previous} vs {media_file})"
                    )
                media_destinations[destination] = media_file
        (src / f"{chapter}.nblink").write_text(
            json.dumps(nblink, ensure_ascii=False), encoding="utf-8"
        )
    return src


def run_sphinx(src: Path, out: Path) -> None:
    if out.exists():
        shutil.rmtree(out)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(
        [sys.executable, "-m", "sphinx", "-b", "singlehtml", "-q", str(src), str(out)],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)
    if result.returncode:
        raise RuntimeError(f"Sphinx build failed for {src}")


def _normalize(text: str) -> str:
    return " ".join(text.split())


def _heading_text(heading) -> str:
    return _normalize(heading.get_text(" ", strip=True))


def _prefix_chapter_ids(section, chapter: str) -> tuple[str, dict[str, str]]:
    """Namespace all IDs inside a chapter and return its section ID and mapping."""
    elements = [section] + section.find_all(id=True)
    id_map = {}
    duplicates = Counter(element.get("id") for element in elements)
    duplicate_ids = [key for key, count in duplicates.items() if count > 1]
    if duplicate_ids:
        raise RuntimeError(f"Duplicate element IDs inside {chapter}: {duplicate_ids[:5]}")

    for element in elements:
        old_id = element.get("id")
        if not old_id:
            continue
        new_id = f"{chapter}{BOOK_PREFIX_SEPARATOR}{old_id}"
        id_map[old_id] = new_id
        element["id"] = new_id

    for link in section.find_all("a", href=True):
        href = link["href"]
        if not href.startswith("#") or len(href) == 1:
            continue
        fragment = href[1:]
        target = id_map.get(fragment) or id_map.get(unquote(fragment))
        if target:
            link["href"] = "#" + target

    section["data-tutorial"] = chapter
    return section["id"], id_map


def _image_data_uri(path: Path) -> str:
    mime = COVER_ART_MIME.get(path.suffix.lower())
    if mime is None:
        raise RuntimeError(f"Unsupported cover image type: {path}")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _build_cover(manifest: dict, volume: dict) -> str:
    cover = volume["cover"]
    commit = os.environ.get("BOOK_COMMIT")
    if commit is None:
        try:
            commit = subprocess.check_output(
                ["git", "rev-parse", "--short=12", "HEAD"],
                cwd=ROOT,
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            commit = ""
    build_date = os.environ.get("BOOK_DATE", date.today().isoformat())
    build_fingerprint = f" · {build_date}" + (f" · {commit}" if commit else "")

    number = str(cover["number"])
    total = len(manifest["volumes"])
    volume_label = f"第 {int(number)} 册"
    book_title = manifest["book_title"]
    title_cn = "动手学"
    title_en = book_title[len(title_cn):] if book_title.startswith(title_cn) else book_title
    title_html = f'<span class="book-cover-title-cn">{html.escape(title_cn)}</span>'
    if title_en:
        title_html += (
            f'<span class="book-cover-title-en">{html.escape(title_en)}</span>'
        )
    accent = html.escape(str(cover["accent"]), quote=True)
    soft = html.escape(str(cover["soft"]), quote=True)
    art_height = int(cover["art_height"])
    art = _image_data_uri(ROOT / cover["art"])

    return f"""
    <section class="book-cover" id="book-cover" aria-label="封面"
      style="--cover-accent: {accent}; --cover-soft: {soft}; --cover-art-height: {art_height}px;">
      <header class="book-cover-top">
        <div class="book-cover-brand">
          <span class="book-cover-brand-en">TeachOpenCADD</span>
          <span class="book-cover-brand-cn">中文版</span>
        </div>
        <div class="book-cover-series">
          <span class="book-cover-series-no">{number}</span>
          <span class="book-cover-series-of">/ {total:02d}</span>
        </div>
      </header>
      <div class="book-cover-rule"></div>
      <div class="book-cover-title-block">
        <p class="book-cover-kicker">{html.escape(manifest.get('tagline', ''))}</p>
        <div class="book-cover-title">{title_html}</div>
        <p class="book-cover-tagline">{html.escape(manifest.get('subtitle', ''))}</p>
      </div>
      <div class="book-cover-volume-block">
        <p class="book-cover-volume-kicker">{volume_label}</p>
        <div class="book-cover-volume-title">{html.escape(cover['title'])}</div>
        <p class="book-cover-volume-en">{html.escape(cover['english'])}</p>
      </div>
      <div class="book-cover-art">
        <img alt="{html.escape(cover['art_alt'], quote=True)}" src="{art}">
      </div>
      <p class="book-cover-caption">
        <span class="book-cover-caption-rule"></span>
        {html.escape(cover['caption'])}
      </p>
      <footer class="book-cover-foot">
        <div class="book-cover-foot-col">
          <p class="book-cover-foot-main">原著 Volkamer Lab</p>
          <p>中文翻译 · ByteTora</p>
        </div>
        <div class="book-cover-foot-col book-cover-foot-right">
          <p class="book-cover-foot-main">bytetora.github.io/teachopencadd-zh</p>
          <p>CC BY 4.0{build_fingerprint}</p>
        </div>
      </footer>
      <div class="book-cover-footer-band"></div>
    </section>
    """


def _build_toc(volume: dict, chapters: list[dict], manifest: dict) -> str:
    rows = []
    for chapter in chapters:
        rows.append(
            '<li><a href="#'
            + html.escape(chapter["anchor"], quote=True)
            + '" data-chapter="'
            + html.escape(chapter["id"], quote=True)
            + '"><span class="book-toc-code">'
            + html.escape(chapter["code"])
            + '</span><span class="book-toc-chapter-title">'
            + html.escape(chapter["title"])
            + '</span><span class="book-toc-page"></span></a></li>'
        )
    toc_class = "book-toc book-toc--dense" if len(chapters) > 10 else "book-toc"
    return f"""
    <nav class="{toc_class}" id="book-toc" aria-label="目录">
      <p class="book-toc-kicker">{html.escape(volume['title'])}</p>
      <p class="book-toc-title">目录</p>
      <ol class="book-toc-list">
        {''.join(rows)}
      </ol>
      <p class="book-toc-note">交互式版本与可运行的 Notebook：<br>{html.escape(manifest.get('online_url', ''))}<br>
      <span class="book-toc-hint">本 PDF 为静态版本；NGLView 等交互式视图、视频和嵌入网页不会显示，请到在线版查看。</span></p>
    </nav>
    """


def transform_html(
    singlehtml: Path,
    output: Path,
    manifest: dict,
    volume: dict,
    css: str,
) -> list[dict]:
    """Turn Sphinx singlehtml into a book HTML with cover, TOC and safe IDs."""
    soup = BeautifulSoup(singlehtml.read_text(encoding="utf-8"), "lxml")
    soup.html["lang"] = "zh-CN"
    if soup.title:
        soup.title.string = f"{manifest['book_title']} · {volume['title']}"

    # These items are screen-only navigation from the Sphinx basic theme.
    for selector in (
        "div.related",
        "div.sphinxsidebar",
        "div.footer",
        "div.clearer",
        "a.headerlink",
    ):
        for element in soup.select(selector):
            element.decompose()

    body_main = soup.find("div", class_="body", attrs={"role": "main"})
    if body_main is None:
        raise RuntimeError("Could not find the Sphinx body container")

    # Remove empty code cells (the notebooks contain a few trailing empty
    # cells).  They otherwise produce an empty code box that can even create
    # a nearly blank page before the next chapter.
    for block in list(body_main.find_all("div", class_="nbinput")):
        input_area = block.select_one(".input_area")
        if input_area is not None and not input_area.get_text(strip=True):
            block.decompose()

    # Saved NGLView/Jupyter widget outputs carry no usable widget state in
    # the notebooks.  Leaving them in produces empty boxes and can even
    # leave a nearly blank page.  The TOC already explains the static limit.
    for script in list(
        body_main.find_all(
            "script", attrs={"type": "application/vnd.jupyter.widget-view+json"}
        )
    ):
        block = script.find_parent("div", class_="nboutput")
        if block is not None:
            block.decompose()
        else:
            script.decompose()

    # Some upstream notebooks contain zero-byte image/png outputs from
    # NGLView's _display_image().  They render as broken images; replace them
    # with a short note instead of embedding broken image links.
    empty_images = 0
    for image in list(body_main.find_all("img")):
        src = image.get("src", "")
        if not src or src.startswith(("data:", "http://", "https://")):
            continue
        local_path = singlehtml.parent / unquote(src.split("?", 1)[0].split("#", 1)[0])
        if local_path.is_file() and local_path.stat().st_size == 0:
            note = soup.new_tag("p", attrs={"class": "book-media-note"})
            note.string = "此处为交互式 3D 视图输出；静态 PDF 不包含该视图，请访问在线版查看。"
            image.replace_with(note)
            empty_images += 1
    if empty_images:
        print(f"[{volume['id']}] replaced {empty_images} empty image outputs")

    # Embedded iframes/videos (e.g. the Google Docs supplement in T016 and
    # the MD movie in T011) cannot be printed.  They also kept their fixed
    # pixel width (900 px), silently making Chromium shrink EVERY page of the
    # volume to fit the paper.  Replace the output block with a note so the
    # static PDF stays at its intended A4 scale.
    embedded_media = 0
    for element in list(body_main.find_all(["iframe", "video", "object", "embed"])):
        block = element.find_parent("div", class_="nboutput")
        note = soup.new_tag("p", attrs={"class": "book-media-note"})
        note.string = (
            "此处为嵌入网页或视频输出；静态 PDF 不包含该内容，请访问在线版查看。"
        )
        if block is not None:
            block.replace_with(note)
        else:
            element.replace_with(note)
        embedded_media += 1
    if embedded_media:
        print(f"[{volume['id']}] replaced {embedded_media} embedded media outputs")

    chapter_sections = {}
    for chapter in volume["chapters"]:
        marker = soup.find("span", id=f"document-{chapter}")
        if marker is None:
            raise RuntimeError(f"Missing Sphinx document marker for {chapter}")
        section = marker.find_next_sibling("section")
        if section is None:
            raise RuntimeError(f"Missing section after document marker for {chapter}")
        section["class"] = list(section.get("class", [])) + ["book-chapter"]
        chapter_sections[chapter] = section

    original_id_counts = Counter()
    for section in chapter_sections.values():
        for element in [section] + section.find_all(id=True):
            original_id = element.get("id")
            if original_id:
                original_id_counts[original_id] += 1

    chapters = []
    globally_unique_ids = {}
    for chapter in volume["chapters"]:
        section = chapter_sections[chapter]
        heading = section.find(["h1", "h2", "h3"])
        if heading is None:
            raise RuntimeError(f"Missing chapter heading for {chapter}")
        title = _heading_text(heading)
        # The chapter heading normally looks like "T023 · 什么是激酶？".
        match = re.match(r"^(T\d{3})\s*[·:：\-–—]?\s*(.*)$", title)
        if match and match.group(1) == chapter and match.group(2):
            code, chapter_title = match.group(1), match.group(2).strip()
        else:
            code, chapter_title = chapter, title
        anchor, id_map = _prefix_chapter_ids(section, chapter)
        for old_id, new_id in id_map.items():
            if original_id_counts[old_id] == 1:
                globally_unique_ids[old_id] = new_id
        chapters.append(
            {
                "id": chapter,
                "code": code,
                "title": chapter_title,
                "full_title": title,
                "anchor": anchor,
            }
        )

    root_section = body_main.find("section", recursive=False)
    if root_section is not None:
        root_heading = root_section.find("h1", recursive=False)
        if root_heading is not None:
            root_heading.decompose()

    cover = BeautifulSoup(_build_cover(manifest, volume), "html.parser").find("section")
    toc = BeautifulSoup(_build_toc(volume, chapters, manifest), "html.parser").find("nav")
    if cover is None or toc is None:
        raise RuntimeError("Failed to create cover or TOC")
    body_main.insert(0, cover)
    body_main.insert(1, toc)

    style = soup.new_tag("style", id="book-print-style")
    style.string = css.replace(CSS_HEADER_TOKEN, volume["title"].replace('"', '\\"'))
    soup.head.append(style)

    unresolved = []
    ids = {element.get("id") for element in soup.find_all(id=True)}
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if href.startswith("#") and len(href) > 1:
            fragment = unquote(href[1:])
            if fragment in ids:
                continue
            target = globally_unique_ids.get(fragment)
            if target:
                link["href"] = "#" + target
            else:
                unresolved.append(fragment)
    if unresolved:
        raise RuntimeError(
            "Unresolved internal links after HTML transform: "
            + ", ".join(sorted(set(unresolved))[:10])
        )

    output.write_text(str(soup), encoding="utf-8")
    return chapters


def _wait_for_mathjax(page) -> None:
    page.wait_for_function(
        "() => window.MathJax && window.MathJax.startup && window.MathJax.startup.promise",
        timeout=60000,
    )
    page.evaluate("() => window.MathJax.startup.promise")


def print_html_to_pdf(html_path: Path, pdf_path: Path) -> list[str]:
    from playwright.sync_api import sync_playwright

    chrome_path = os.environ.get("CHROME_PATH")
    with sync_playwright() as playwright:
        launch_kwargs = {"headless": True}
        if chrome_path:
            launch_kwargs["executable_path"] = chrome_path
        browser = playwright.chromium.launch(**launch_kwargs)
        try:
            page = browser.new_page(viewport={"width": 657, "height": 980})
            print("  loading HTML in Chromium ...", flush=True)
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle", timeout=180000)
            print("  waiting for MathJax ...", flush=True)
            _wait_for_mathjax(page)
            page.evaluate(
                "async () => { await document.fonts.ready; "
                "await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); }"
            )
            broken_images = page.evaluate(
                "() => [...document.images]"
                ".filter(i => !i.complete || !i.naturalWidth)"
                ".map(i => i.currentSrc || i.src)"
            )
            if broken_images:
                raise RuntimeError(
                    "Failed to load images in Chromium: "
                    + ", ".join(broken_images[:5])
                )
            print("  layout check ...", flush=True)
            page.emulate_media(media="print")
            overflow = page.evaluate(
                """
                () => {
                  const body = document.querySelector('div.body');
                  const selectors = 'div.body table, div.body mjx-container[display="true"]';
                  for (const el of document.querySelectorAll(selectors)) {
                    const available = el.parentElement.clientWidth;
                    const rectWidth = el.getBoundingClientRect().width;
                    let factor = 1;
                    if (rectWidth > available + 1) factor = available / rectWidth;
                    if (el.scrollWidth > el.clientWidth + 1) {
                      factor = Math.min(factor, el.clientWidth / el.scrollWidth);
                    }
                    if (factor < 1) el.style.zoom = factor * 0.96;
                  }
                  return [...document.querySelectorAll('div.body p, div.body pre, div.body table, div.body mjx-container[display="true"]')]
                    .filter(el => {
                      if (el.scrollWidth > el.clientWidth + 2) return true;
                      const r = el.getBoundingClientRect();
                      const pr = el.parentElement.getBoundingClientRect();
                      return r.right > pr.right + 2;
                    })
                    .map(el => el.textContent.replace(/\\s+/g, ' ').slice(0, 80));
                }
                """
            )
            if overflow:
                print(
                    "WARNING: overflowing elements before PDF export: "
                    + " | ".join(overflow[:8]),
                    file=sys.stderr,
                )
            page_overflow = page.evaluate(
                """
                () => {
                  const cover = document.querySelector('#book-cover');
                  const pageWidth = cover
                    ? cover.getBoundingClientRect().width
                    : document.documentElement.clientWidth;
                  return document.documentElement.scrollWidth - pageWidth;
                }
                """
            )
            if page_overflow > 2:
                raise RuntimeError(
                    "Printable content is wider than the page "
                    f"({page_overflow:.0f}px overflow); Chromium would shrink "
                    "the whole PDF. Remove or resize the offending element."
                )
            print("  printing PDF ...", flush=True)
            page.pdf(
                path=str(pdf_path),
                format="A4",
                prefer_css_page_size=True,
                print_background=True,
                outline=True,
                tagged=True,
            )
            print("  PDF printed.", flush=True)
            return overflow
        finally:
            browser.close()


def _normalized_page_text(doc, page_number: int) -> str:
    return _normalize(doc[page_number - 1].get_text())


def chapter_page_numbers(
    pdf_path: Path, chapters: list[dict]
) -> dict[str, int]:
    """Read chapter start pages from the Chromium PDF outline."""
    doc = pymupdf.open(pdf_path)
    try:
        outline_entries = doc.get_toc(simple=True)
        top_level_entries = [
            (title, page) for level, title, page in outline_entries if level == 1
        ]
        result = {}
        if len(top_level_entries) == len(chapters):
            for chapter, (title, page) in zip(chapters, top_level_entries):
                expected = _normalize(chapter.get("full_title", chapter["title"]))
                if _normalize(title) == expected:
                    result[chapter["id"]] = page

        if len(result) != len(chapters):
            # Fallback for a browser that does not emit usable bookmarks.
            # The cover is page 1 and the generated TOC starts on page 2;
            # further TOC pages can be recognised by containing several
            # chapter titles.  Search chapter titles in manifest order and
            # never go back to an earlier page.
            titles = {
                chapter["id"]: _normalize(chapter.get("full_title", chapter["title"]))
                for chapter in chapters
            }
            page_texts = [
                _normalized_page_text(doc, page_number)
                for page_number in range(1, doc.page_count + 1)
            ]
            toc_pages = {2}
            toc_pages.update(
                page_number
                for page_number, text in enumerate(page_texts, start=1)
                if sum(1 for title in titles.values() if title and title in text) >= 2
            )
            result = {}
            cursor = 1
            for chapter in chapters:
                title = titles[chapter["id"]]
                found = None
                for page_number in range(cursor + 1, doc.page_count + 1):
                    if page_number in toc_pages:
                        continue
                    if title and title in page_texts[page_number - 1]:
                        found = page_number
                        break
                if found is None:
                    raise RuntimeError(
                        f"Could not find chapter title in PDF text: {chapter['full_title']}"
                    )
                result[chapter["id"]] = found
                cursor = found
        if len(result) != len(chapters):
            missing = [chapter["id"] for chapter in chapters if chapter["id"] not in result]
            raise RuntimeError(f"Could not determine page numbers for: {missing}")
        if list(result.values()) != sorted(result.values()):
            raise RuntimeError("Chapter page numbers are not in manifest order")
        return result
    finally:
        doc.close()


def update_toc_pages(html_path: Path, page_numbers: dict[str, int]) -> bool:
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "lxml")
    changed = False
    for link in soup.select("a.book-toc-list a[data-chapter], a[data-chapter]"):
        chapter_id = link.get("data-chapter")
        page_span = link.select_one(".book-toc-page")
        if page_span is None or chapter_id not in page_numbers:
            continue
        value = str(page_numbers[chapter_id])
        if page_span.get_text(strip=True) != value:
            page_span.string = value
            changed = True
    if changed:
        html_path.write_text(str(soup), encoding="utf-8")
    return changed


def annotate_pdf_metadata(pdf_path: Path, title: str) -> None:
    doc = pymupdf.open(pdf_path)
    try:
        document_title = f"动手学CADD · {title}"
        metadata = doc.metadata or {}
        metadata.update(
            {
                "title": document_title,
                "author": "Volkamer Lab / ByteTora",
                "subject": "TeachOpenCADD 中文教程",
                "keywords": "CADD, 计算辅助药物设计, TeachOpenCADD, 教程",
                "creator": "Sphinx + Chromium (Playwright)",
            }
        )
        doc.set_metadata(metadata)
        tmp = pdf_path.with_name(pdf_path.name + ".metadata.tmp")
        doc.save(tmp, garbage=3, deflate=True)
        doc.close()
        os.replace(tmp, pdf_path)
    finally:
        if not doc.is_closed:
            doc.close()


def build_volume(
    manifest: dict,
    volume: dict,
    tutorials: dict[str, Path],
) -> Path:
    workdir = BUILD_ROOT / volume["id"]
    if workdir.exists():
        shutil.rmtree(workdir)
    workdir.mkdir(parents=True)
    src = write_sphinx_source(manifest, volume, tutorials, workdir)
    singlehtml = workdir / "singlehtml"
    run_sphinx(src, singlehtml)

    html_path = singlehtml / "book.html"
    css = CSS_PATH.read_text(encoding="utf-8")
    chapters = transform_html(singlehtml / "index.html", html_path, manifest, volume, css)

    pdf_path = workdir / volume["filename"]
    print(f"[{volume['id']}] printing {pdf_path.name} ...", flush=True)
    overflow = print_html_to_pdf(html_path, pdf_path)
    page_numbers = chapter_page_numbers(pdf_path, chapters)

    # The first pass had empty page-number fields.  Adding them can make the
    # TOC flow onto a new page, so iterate until the page numbers stabilise.
    for _pass in range(3):
        changed = update_toc_pages(html_path, page_numbers)
        if not changed:
            break
        print_html_to_pdf(html_path, pdf_path)
        new_numbers = chapter_page_numbers(pdf_path, chapters)
        if new_numbers == page_numbers:
            break
        page_numbers = new_numbers
    else:
        raise RuntimeError(f"TOC page numbers did not stabilise for {volume['id']}")

    annotate_pdf_metadata(pdf_path, volume["title"])
    doc = pymupdf.open(pdf_path)
    try:
        print(
            f"[{volume['id']}] {doc.page_count} pages, "
            f"{len(doc.get_toc())} bookmarks, {pdf_path.stat().st_size / 1024 / 1024:.1f} MB",
            flush=True,
        )
    finally:
        doc.close()
    if overflow:
        print(
            f"WARNING: {len(overflow)} elements overflowed the printable width.",
            file=sys.stderr,
        )
    return pdf_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--volume",
        action="append",
        default=[],
        help="volume id to build (repeatable)",
    )
    parser.add_argument("--all", action="store_true", help="build all volumes")
    args = parser.parse_args(argv)

    manifest = load_manifest()
    if args.all:
        # Run each volume in a fresh process.  Chromium's PDF export is
        # noticeably more reliable when a process does not reuse a browser
        # session for a very large volume after several earlier exports.
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        for volume in manifest["volumes"]:
            result = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()), "--volume", volume["id"]],
                cwd=ROOT,
                env=env,
            )
            if result.returncode:
                return result.returncode
        return 0
    elif args.volume:
        volumes = select_volumes(manifest, args.volume)
    else:
        parser.error("select at least one volume with --volume or use --all")

    tutorials = find_tutorials()
    for volume in volumes:
        build_volume(manifest, volume, tutorials)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
