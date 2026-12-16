"""Tests for Milestone M06 professional execution tools."""

import pytest
from pathlib import Path
from ayat.tools.documents import DocumentParser

def test_document_parser():
    # Test reading non-existent PDF raises FileNotFoundError
    with pytest.raises(FileNotFoundError):
        DocumentParser.extract_text_from_pdf("nonexistent.pdf")
