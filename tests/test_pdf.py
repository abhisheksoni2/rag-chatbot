from pathlib import Path
import pytest
from app.pdf import parse_pdf

DATA = Path("tests/data")


def test_valid_pdf():
    doc = parse_pdf(DATA / "sample.pdf")
    assert doc.pages > 0
    assert doc.text


def test_empty_pdf():
    with pytest.raises(ValueError):
        parse_pdf(DATA / "empty.pdf")


def test_corrupt_pdf():
    with pytest.raises(ValueError):
        parse_pdf(DATA / "corrupt.pdf")
