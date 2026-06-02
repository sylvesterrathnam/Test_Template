# import os
# from file_converter.converter import json_to_csv, csv_to_json
#
#
# def test_json_to_csv(tmp_path):
#     out = tmp_path / "out.csv"
#     json_to_csv("sample_data/input.json", out)
#     assert os.path.exists(out)
#
#
# def test_csv_to_json(tmp_path):
#     out = tmp_path / "out.json"
#     csv_to_json("sample_data/input.csv", out)
#     assert os.path.exists(out)

import os
from pathlib import Path
from file_converter.converter import json_to_csv, csv_to_json


def test_json_to_csv(tmp_path: Path) -> None:
    out = tmp_path / "out.csv"
    json_to_csv("sample_data/input.json", str(out))
    assert os.path.exists(out)


def test_csv_to_json(tmp_path: Path) -> None:
    out = tmp_path / "out.json"
    csv_to_json("sample_data/input.csv", str(out))
    assert os.path.exists(out)
