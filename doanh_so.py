SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]

def make_staff():
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    code = code.strip().upper()
    for employee in staff:
        if employee[0].strip().upper() == code:
            return employee
    return None


def _require_staff(staff, code):
    employee = find_staff(staff, code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    return employee


def _parse_positive(text, message):
    try:
        return parse_positive(text, message)
    except ValueError:
        raise ValueError(message) from None


def add_sales(staff, code, amount_text):
    employee = _require_staff(staff, code)
    amount = _parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    employee[2] += amount
    return employee


def remove_staff(staff, code):
    employee = _require_staff(staff, code)
    staff.remove(employee)
    return employee


def ranking(staff):
    return sorted(staff, key=lambda employee: employee[2], reverse=True)


def best_and_worst(staff):
    employees = iter(staff)
    best = worst = next(employees, None)
    if best is None:
        return None, None
    for employee in employees:
        sales = employee[2]
        if sales > best[2]:
            best = employee
        if sales < worst[2]:
            worst = employee
    return best, worst


def count_kpi(staff, threshold_text):
    threshold = _parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    return sum(1 for employee in staff if employee[2] >= threshold)


def average_sales(staff):
    if not staff:
        return None
    return sum(employee[2] for employee in staff) / len(staff)
