from provinces import normalize_name

NEW_WARDS = {
    "Cà Mau": {
        "xã Tân Thuận": ["Tân Đức", "Tân Thuận"],
        "xã Tân Tiến": ["Nguyễn Huân", "Tân Tiến"],
        "xã Tạ An Khương": ["Tạ An Khương Đông", "Tạ An Khương Nam", "Tạ An Khương"],
        "xã Trần Phán": ["Tân Trung", "Trần Phán"],
        "xã Thanh Tùng": ["Ngọc Chánh", "Thanh Tùng"],
        "xã Đầm Dơi": ["Đầm Dơi", "Tân Duyệt", "Tân Dân", "Tạ An Khương"],
        "xã Quách Phẩm": ["Quách Phẩm Bắc", "Quách Phẩm"],
        "xã U Minh": ["Khánh Tiến", "Khánh Hòa", "Khánh Thuận", "Khánh Lâm"],
        "xã Nguyễn Phích": ["U Minh", "Nguyễn Phích", "Khánh Thuận"],
        "xã Khánh Lâm": ["Khánh Hội", "Nguyễn Phích", "Khánh Lâm"],
        "xã Khánh An": ["Khánh An", "Nguyễn Phích"],
        "xã Phan Ngọc Hiển": ["Rạch Gốc", "Viên An Đông", "Tân Ân"],
        "xã Đất Mũi": ["Đất Mũi", "Viên An", "Tân Ân"],
        "xã Tân Ân": ["Tam Giang Tây", "Tân Ân Tây"],
        "xã Khánh Bình": ["Khánh Bình Đông", "Khánh Bình"],
        "xã Đá Bạc": ["Khánh Bình Tây", "Khánh Bình Tây Bắc", "Trần Hợi"],
        "xã Khánh Hưng": ["Khánh Hải", "Khánh Hưng"],
        "xã Sông Đốc": ["Sông Đốc", "Phong Điền"],
        "xã Trần Văn Thời": ["Trần Văn Thời", "Khánh Lộc", "Phong Lạc", "Lợi An", "Trần Hợi", "Phong Điền"],
        "xã Thới Bình": ["Thới Bình"],
        "xã Trí Phải": ["Trí Lực", "Tân Phú", "Trí Phải"],
        "xã Tân Lộc": ["Tân Lộc Bắc", "Tân Lộc Đông", "Tân Lộc"],
        "xã Hồ Thị Kỷ": ["Hồ Thị Kỷ"],
        "xã Biển Bạch": ["Tân Bằng", "Biển Bạch Đông", "Biển Bạch"],
        "xã Đất Mới": ["Lâm Hải", "Đất Mới", "Năm Căn", "Hàm Rồng", "Viên An"],
        "xã Năm Căn": ["Hàng Vịnh", "Năm Căn", "Hàm Rồng"],
        "xã Tam Giang": ["Hiệp Tùng", "Tam Giang Đông", "Tam Giang"],
        "xã Cái Đôi Vàm": ["Cái Đôi Vàm", "Nguyễn Việt Khái"],
        "xã Nguyễn Việt Khái": ["Tân Hưng Tây", "Rạch Chèo", "Việt Thắng"],
        "xã Phú Tân": ["Tân Hải", "Phú Tân"],
        "xã Phú Mỹ": ["Phú Thuận", "Phú Mỹ", "Hòa Mỹ"],
        "xã Lương Thế Trân": ["Thạnh Phú", "Phú Hưng", "Lương Thế Trân", "Lợi An"],
        "xã Tân Hưng": ["Tân Hưng", "Đông Hưng", "Đông Thới", "Hòa Mỹ"],
        "xã Hưng Mỹ": ["Hưng Mỹ", "Tân Hưng Đông", "Hòa Mỹ"],
        "xã Cái Nước": ["Cái Nước", "Trần Thới", "Đông Hưng", "Đông Thới", "Tân Hưng Đông"],
        "phường An Xuyên": ["Phường 1", "Phường 2", "Phường 9", "Tân Xuyên", "An Xuyên"],
        "phường Lý Văn Lâm": ["Phường 8", "Lý Văn Lâm", "Lợi An"],
        "phường Tân Thành": ["Phường 5", "Tân Thành", "Phường 7", "Phường 6", "Định Bình", "Tắc Vân"],
        "phường Hòa Thành": ["Hòa Tân", "Hòa Thành", "Phường 7", "Phường 6", "Định Bình", "Tắc Vân"],
    },
    "Bạc Liêu": {
        "xã Phong Thạnh": ["Tân Thạnh", "Phong Thạnh Tây", "Tân Phong"],
        "xã Hồng Dân": ["Ngan Dừa", "Lộc Ninh", "Ninh Hòa"],
        "xã Vĩnh Lộc": ["Vĩnh Lộc A", "Vĩnh Lộc"],
        "xã Ninh Thạnh Lợi": ["Ninh Thạnh Lợi A", "Ninh Thạnh Lợi"],
        "xã Ninh Quới": ["Ninh Quới A", "Ninh Quới"],
        "xã Gành Hào": ["Gành Hào", "Long Điền Tây"],
        "xã Định Thành": ["An Phúc", "Định Thành A", "Định Thành"],
        "xã An Trạch": ["An Trạch A", "An Trạch"],
        "xã Long Điền": ["Điền Hải", "Long Điền"],
        "xã Đông Hải": ["Long Điền Đông", "Long Điền Đông A"],
        "xã Hòa Bình": ["Hòa Bình", "Vĩnh Mỹ A", "Long Thạnh"],
        "xã Vĩnh Mỹ": ["Minh Diệu", "Vĩnh Bình", "Vĩnh Mỹ B"],
        "xã Vĩnh Hậu": ["Vĩnh Thịnh", "Vĩnh Hậu A", "Vĩnh Hậu"],
        "xã Phước Long": ["thị trấn Phước Long", "Vĩnh Phú Đông"],
        "xã Vĩnh Phước": ["xã Phước Long", "Vĩnh Phú Tây"],
        "xã Phong Hiệp": ["Phong Thạnh Tây A", "Phong Thạnh Tây B"],
        "xã Vĩnh Thanh": ["Hưng Phú", "Vĩnh Thanh"],
        "xã Vĩnh Lợi": ["Châu Hưng", "Châu Hưng A"],
        "xã Hưng Hội": ["Hưng Thành", "Hưng Hội"],
        "xã Châu Thới": ["Vĩnh Hưng", "Vĩnh Hưng A", "Châu Thới"],
        "phường Bạc Liêu": ["Phường 1", "Phường 2", "Phường 3", "Phường 7", "Phường 8"],
        "phường Vĩnh Trạch": ["Phường 5", "Vĩnh Trạch"],
        "phường Hiệp Thành": ["Nhà Mát", "Vĩnh Trạch Đông", "Hiệp Thành"],
        "phường Giá Rai": ["Phường 1", "Hộ Phòng", "Phong Thạnh", "Phong Thạnh A"],
        "phường Láng Tròn": ["Láng Tròn", "Phong Tân", "Phong Thạnh Đông"],
    },
}


def normalize_ward_name(name):
    name = normalize_name(name)
    for prefix in ["xa ", "phuong ", "thi tran "]:
        name = name.removeprefix(prefix)
    return name


def find_new_wards(old_province, old_ward):
    wards_of_province = NEW_WARDS[old_province]
    result = []
    for new_ward in wards_of_province:
        for merged_ward in wards_of_province[new_ward]:
            if normalize_ward_name(merged_ward) == normalize_ward_name(old_ward):
                result.append(new_ward)
    return result
