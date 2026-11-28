"""Lọc dữ liệu theo khu vực và dựng DataFrame kết quả xổ số."""

import logging

import pandas as pd

from .config import REGION_NAME

logger = logging.getLogger(__name__)


def filter_region(draws, region_name=REGION_NAME):
    # Bước 1: Tạo một danh sách rỗng để chứa kết quả sau khi lọc
    ket_qua_loc = []

    # Bước 2: Duyệt qua từng kỳ quay trong danh sách draws
    for ky_quay in draws:
        # Bước 3: Bóc tách từng lớp để lấy tên khu vực của kỳ quay hiện tại
        thong_tin_tinh = ky_quay["province"]
        thong_tin_mien = thong_tin_tinh["region"]
        ten_mien_hien_tai = thong_tin_mien["name"]

        # Bước 4: So sánh nếu đúng là miền cần tìm thì bỏ vào giỏ kết quả
        if ten_mien_hien_tai == region_name:
            ket_qua_loc.append(ky_quay)

    # Bước 5: Trả về danh sách đã lọc xong
    return ket_qua_loc


def to_dataframe(draws: list[dict]) -> pd.DataFrame:
    """Dựng DataFrame với cột ngày và 3 giải đầu (Đặc Biệt, Nhất, Nhì)."""
    rows = []
    for draw in draws:
        if len(draw["results"]) < 3:
            logger.warning("Bỏ qua kỳ %s: chưa đủ kết quả (results=%d)", draw["date"], len(draw["results"]))
            continue
        rows.append(
            {
                "date": draw["date"],
                "KetquaDB": ", ".join(draw["results"][0]["values"]),
                "KetquaG1": ", ".join(draw["results"][1]["values"]),
                "KetquaG2": ", ".join(draw["results"][2]["values"]),
            }
        )
    return pd.DataFrame(rows)


def export_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False, encoding="utf-8")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    test_data = [
        {
            "date": "2026-11-25",
            "province": {
                "region": {
                    "name": "Miền Bắc"
                }
            },
            "results": [
                {"values": ["12345"]},
                {"values": ["67890"]},
                {"values": ["11111", "22222"]}
            ]
        },
        {
            "date": "2026-11-25",
            "province": {
                "region": {
                    "name": "Miền Nam"
                }
            },
            "results": [
                {"values": ["33333"]},
                {"values": ["44444"]},
                {"values": ["55555", "66666"]}
            ]
        },
        {
            "date": "2026-11-24",
            "province": {
                "region": {
                    "name": "Miền Bắc"
                }
            },
            "results": [
                {"values": ["77777"]},
                {"values": ["88888"]}
            ]
        }
    ]

    # Test 1: Lọc khu vực
    filtered_data = filter_region(test_data)
    print("Test 1 - Filter region:")
    print(filtered_data)

    assert len(filtered_data) == 2
    print("TEST 1 PASSED!")

    # Test 2: Chuyển sang DataFrame
    df = to_dataframe(filtered_data)
    print("\nTest 2 - DataFrame:")
    print(df)

    assert len(df) == 1
    assert list(df.columns) == ["date", "KetquaDB", "KetquaG1", "KetquaG2"]
    print("TEST 2 PASSED!")

    # Test 3: Xuất CSV
    export_csv(df, "test_transform.csv")
    print("\nĐã xuất file test_transform.csv")

    # Test 4: Kiểm tra file CSV
    check_df = pd.read_csv("test_transform.csv")

    assert len(check_df) == 1
    assert check_df.iloc[0]["KetquaDB"] == "12345"
    print("TEST 3 PASSED!")

    print("\nALL TESTS PASSED!")