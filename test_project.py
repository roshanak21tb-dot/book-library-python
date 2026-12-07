import pytest

from project import (
    add_book,
    search_books,
    update_status,
    display_books,
    load_books,
    save_books,
)


def test_add_book():
    books = []

    assert add_book(books, "Harry Potter", "J. K. Rowling")
    assert len(books) == 1
    assert books[0]["read"] is False


def test_add_book_empty_fields():
    books = []

    assert not add_book(books, "", "J. K. Rowling")
    assert not add_book(books, "Harry Potter", "")
    assert books == []


def test_search_books():
    books = [
        {"title": "Harry Potter", "author": "J. K. Rowling",
         "read": False},
        {"title": "The Hobbit", "author": "J. R. R. Tolkien",
         "read": True},
    ]

    assert len(search_books(books, "harry")) == 1
    assert len(search_books(books, "tolkien")) == 1
    assert search_books(books, "unknown") == []


def test_update_status():
    books = [
        {"title": "Harry Potter", "author": "J. K. Rowling",
         "read": False}
    ]

    assert update_status(books, "harry potter", True)
    assert books[0]["read"] is True
    assert not update_status(books, "Unknown", True)


def test_display_books(capsys):
    books = [
        {"title": "Harry Potter", "author": "J. K. Rowling",
         "read": False}
    ]

    display_books(books)
    output = capsys.readouterr().out

    assert "Harry Potter" in output
    assert "Not read" in output


def test_display_empty_library(capsys):
    display_books([])
    assert "empty" in capsys.readouterr().out.lower()


def test_save_and_load_books(tmp_path, monkeypatch):
    import project

    test_file = tmp_path / "books.json"
    monkeypatch.setattr(project, "DATA_FILE", test_file)

    books = [
        {"title": "The Hobbit", "author": "J. R. R. Tolkien",
         "read": True}
    ]

    assert save_books(books)
    assert load_books() == books


def test_load_missing_file(tmp_path, monkeypatch):
    import project

    monkeypatch.setattr(
        project, "DATA_FILE", tmp_path / "missing.json"
    )

    assert load_books() == []


def test_load_invalid_json(tmp_path, monkeypatch):
    import project

    test_file = tmp_path / "books.json"
    test_file.write_text("{invalid json", encoding="utf-8")
    monkeypatch.setattr(project, "DATA_FILE", test_file)

    assert load_books() == []