"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def _merge_all(a, b, comparisons=None):
    """Gộp đầy đủ hai list tăng dần; O(n + m) thời gian và O(n + m) bộ nhớ."""
    i = 0
    j = 0
    merged = []

    while i < len(a) and j < len(b):
        if comparisons is not None:
            comparisons[0] += 1
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    while i < len(a):
        merged.append(a[i])
        i += 1

    while j < len(b):
        merged.append(b[j])
        j += 1

    return merged


def median_v1(a, b):
    """Gộp toàn bộ hai list rồi lấy giữa; O(n + m) thời gian, O(n + m) bộ nhớ."""
    merged = _merge_all(a, b)
    total = len(merged)

    if total == 0:
        return None

    middle = total // 2
    if total % 2 == 1:
        return merged[middle]

    return (merged[middle - 1] + merged[middle]) / 2


def _median_scan(a, b, comparisons=None):
    """Chỉ duyệt tới vị trí giữa; O(n + m) thời gian, O(1) bộ nhớ phụ."""
    total = len(a) + len(b)
    if total == 0:
        return None

    right_middle = total // 2
    left_middle = right_middle - 1
    i = 0
    j = 0
    previous = None
    current = None

    for position in range(right_middle + 1):
        previous = current

        if i < len(a) and j < len(b):
            if comparisons is not None:
                comparisons[0] += 1
            if a[i] <= b[j]:
                current = a[i]
                i += 1
            else:
                current = b[j]
                j += 1
        elif i < len(a):
            current = a[i]
            i += 1
        else:
            current = b[j]
            j += 1

    if total % 2 == 1:
        return current

    return (previous + current) / 2


def median_v2(a, b):
    """Duyệt hai list tới giữa mà không tạo list gộp; O(n + m) thời gian, O(1) bộ nhớ."""
    return _median_scan(a, b)


def median_line(a, b):
    """Tạo dòng hiển thị từ median_v2; O(n + m) thời gian, O(1) bộ nhớ phụ."""
    median = median_v2(a, b)

    if median is None:
        return "Không có dữ liệu giá"

    if median == int(median):
        return f"Giá trung vị: {int(median)} nghìn"

    return f"Giá trung vị: {median:.1f} nghìn"


if __name__ == "__main__":
    app = [250, 260, 290, 310]
    agency = [240, 275, 280]
    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)
