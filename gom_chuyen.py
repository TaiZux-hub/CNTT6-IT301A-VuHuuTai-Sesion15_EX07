def group_by_district(trips, districts):
    # Mỗi quận có một list riêng; giữ nguyên thứ tự quận được theo dõi.
    groups = {district: [] for district in districts}

    for code, district in trips:
        if district in groups:
            groups[district].append(code)
        else:
            groups.setdefault("Khác", []).append(code)

    return groups


def busiest(groups):
    # Chỉ thay kết quả khi tìm được quận đông hơn; hòa thì giữ quận trước.
    if not groups:
        return None

    busiest_district = None
    max_trips = -1

    for district, codes in groups.items():
        if len(codes) > max_trips:
            busiest_district = district
            max_trips = len(codes)

    return busiest_district


trips = [
    ("CX101", "Ba Đình"),
    ("CX102", "Cầu Giấy"),
    ("CX103", "Ba Đình"),
    ("CX104", "Long Biên"),
    ("CX105", "Cầu Giấy"),
    ("CX106", "Ba Đình"),
    ("CX107", "Gia Lâm"),
]
groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
for district in groups:
    print(district, "->", groups[district])
print("Đông nhất:", busiest(groups))
