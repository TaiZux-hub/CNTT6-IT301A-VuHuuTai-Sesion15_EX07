from gom_chuyen import group_by_district, busiest


def test_scenario_expected_output_data():
    trips = [
        ("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"),
        ("CX103", "Ba Đình"), ("CX104", "Long Biên"),
        ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"),
        ("CX107", "Gia Lâm"),
    ]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    assert groups == {
        "Ba Đình": ["CX101", "CX103", "CX106"],
        "Cầu Giấy": ["CX102", "CX105"],
        "Hai Bà Trưng": [],
        "Khác": ["CX104", "CX107"],
    }
    assert busiest(groups) == "Ba Đình"


def test_no_trips_keeps_monitored_districts():
    groups = group_by_district([], ["Ba Đình", "Cầu Giấy"])
    assert groups == {"Ba Đình": [], "Cầu Giấy": []}
    assert busiest(groups) == "Ba Đình"


def test_all_trips_outside_monitored_districts():
    groups = group_by_district(
        [("CX1", "Long Biên"), ("CX2", "Gia Lâm")],
        ["Ba Đình", "Cầu Giấy"],
    )
    assert groups == {
        "Ba Đình": [], "Cầu Giấy": [], "Khác": ["CX1", "CX2"]
    }
    assert busiest(groups) == "Khác"


def test_empty_district_list():
    groups = group_by_district(
        [("CX1", "Long Biên"), ("CX2", "Gia Lâm")], []
    )
    assert groups == {"Khác": ["CX1", "CX2"]}
    assert busiest(groups) == "Khác"
    assert busiest({}) is None


def test_tie_keeps_first_and_longest_name_does_not_win():
    tied = {
        "Quận có tên rất dài": ["A"],
        "Ba Đình": ["B"],
        "Cầu Giấy": [],
    }
    assert busiest(tied) == "Quận có tên rất dài"

    # Quận tên dài nhất ít chuyến nhất; quận có nhiều chuyến phải thắng.
    groups = {
        "Quận có tên dài nhất trong danh sách": ["A"],
        "Ba Đình": ["B", "C", "D"],
        "Cầu Giấy": ["E", "F"],
    }
    assert busiest(groups) == "Ba Đình"
