import pytest
from src.file_converter.validator import validate_data


def test_valid() -> None:
    assert validate_data([{"a": 1}, {"a": 2}])


def test_empty() -> None:
    with pytest.raises(ValueError):
        validate_data([])


def test_invalid_type() -> None:
    with pytest.raises(TypeError):
        validate_data("bad")  # type: ignore[arg-type]
