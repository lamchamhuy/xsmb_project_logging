"""Đọc/ghi dữ liệu ra file JSON."""

import json


def save_json(data, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    test_data = [
        {"name": "Lâm", "age": 21},
        {"name": "Nam", "age": 22}
    ]

    test_file = "test_storage.json"

    save_json(test_data, test_file)
    print("Đã ghi file JSON thành công!")

    loaded_data = load_json(test_file)
    print("Dữ liệu đọc được:", loaded_data)

    assert test_data == loaded_data
    print("TEST PASSED: Dữ liệu ghi và đọc giống nhau!")