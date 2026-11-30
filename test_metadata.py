import pytest
from pathlib import Path

from metadata import (
    Metadata, Name, Cover, Format,
    Duration, SupportedFormats
)
from exceptions import InvalidFormatError


def test_metadata_valid():
    md = Metadata()
    md.name = "Test"
    md.value = "Value"
    md.Validate()

    assert md.valid is True


def test_metadata_without_value():
    md = Metadata()
    md.name = "Test"
    md.Validate()

    assert md.valid is False


def test_name_valid():
    md = Name()
    md.value = "Test"
    md.Validate()

    assert md.valid is True


def test_name_empty():
    md = Name()
    md.value = ""
    md.Validate()

    assert md.valid is False

def test_cover_existing_file(tmp_path):
    file = tmp_path / "cover.jpg"
    file.touch()

    md = Cover()
    md.value = file
    md.Validate()

    assert md.valid is True


def test_cover_missing_file(tmp_path):
    md = Cover()
    md.value = tmp_path / "missing.jpg"
    md.Validate()

    assert md.valid is False


@pytest.mark.parametrize("file_format", SupportedFormats)
def test_format_valid(file_format):
    md = Format()
    md.value = file_format
    md.Validate()

    assert md.valid is True


def test_format_invalid():
    md = Format()
    md.value = "INVALID"

    with pytest.raises(InvalidFormatError):
        md.Validate()


def test_duration_zero():
    md = Duration()
    md.value = 0.0
    md.Validate()

    assert md.valid is True


def test_duration_negative():
    md = Duration()
    md.value = -1.0
    md.Validate()

    assert md.valid is False
