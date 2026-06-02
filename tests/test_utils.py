from file_converter.utils import write_json, read_json
from pathlib import Path


def test_json_rw(tmp_path: Path) -> None:
    file = tmp_path / "test.json"
    data = [{"a": 1}]
    write_json(data, str(file))
    assert read_json(str(file)) == data
