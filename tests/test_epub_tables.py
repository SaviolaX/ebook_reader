from types import SimpleNamespace

import ebooklib
from bs4 import BeautifulSoup
from PySide6.QtGui import QTextTable

from ebooks_reader.formats.epub import load_epub
from ebooks_reader.ui.reader_view import ReaderView


def test_epub_tables_have_visible_borders(monkeypatch, qapp):
    class Chapter:
        media_type = "application/xhtml+xml"

        def get_type(self):
            return ebooklib.ITEM_DOCUMENT

        def get_name(self):
            return "chapter.xhtml"

        def get_content(self):
            return b"""<html><head><style>table { border: 1px solid }</style></head>
                <body><table style="border: 1px solid">
                <tr><th>Heading</th><td>Value</td></tr></table></body></html>"""

    chapter = Chapter()
    book = SimpleNamespace(
        spine=[("chapter", "yes")],
        toc=[],
        get_metadata=lambda *args: [],
        get_item_with_id=lambda _: chapter,
        get_items=lambda: [chapter],
        get_items_of_type=lambda _: [],
    )
    monkeypatch.setattr("ebooks_reader.formats.epub.epub.read_epub", lambda *a, **k: book)

    loaded = load_epub("book.epub")
    table = BeautifulSoup(loaded.html, "html.parser").table
    assert table["border"] == "1"
    assert table["cellspacing"] == "0"
    assert "style" not in table.attrs

    view = ReaderView()
    view.set_book(loaded.html, loaded.resources)
    tables = [frame for frame in view.document().rootFrame().childFrames()
              if isinstance(frame, QTextTable)]
    assert len(tables) == 1
    assert tables[0].format().border() > 0
    assert tables[0].rows() == 1
    assert tables[0].columns() == 2
