import pytest
from src.parsers.base_parser import BaseParser

def test_normalize_text():
    parser = BaseParser()
    raw = "  Hello  “World”  "
    # Step 10.2.1: Test valid normalization
    assert parser.normalize_text(raw) == 'Hello "World"'

def test_extract_cta():
    parser = BaseParser()
    # Step 10.2.1: Test pattern matching
    assert parser.extract_cta("Click here for more") == "Click here"
    assert parser.extract_cta("No button here") is None
