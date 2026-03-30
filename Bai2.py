import numpy as np


attendance = np.array([
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 0, 1, 1, 0, 1, 1],
    [1, 0, 0, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 0, 1, 1, 1],
    [0, 1, 1, 0, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 0, 1, 1, 1],
    [1, 1, 1, 0, 1, 1, 1, 1],
    [1, 1, 0, 0, 1, 0, 1, 1],
    [1, 1, 1, 1, 1, 0, 1, 1]
])

student_ids = np.arange(1, attendance.shape[0] + 1)
present_count = attendance.sum(axis=1)
rate = present_count / attendance.shape[1] * 100
warning_idx = np.where(rate < 75)[0]
absent_count_by_session = (attendance == 0).sum(axis=0)
worst_session = np.argmax(absent_count_by_session)
full_attendance = np.where(np.all(attendance == 1, axis=1))[0]
two_absent_in_row = np.where(
    np.any((attendance[:, :-1] == 0) & (attendance[:, 1:] == 0), axis=1)
)[0]

print("=== BAI 2: PHAN TICH CHUYEN CAN ===")
print("Ma tran chuyen can:")
print(attendance)

print("\n1. Tong so buoi di hoc cua tung sinh vien")
for sid, count in zip(student_ids, present_count):
    print(f"Sinh vien {sid}: {count}/8 buoi")

print("\n2. Ti le chuyen can (%)")
for sid, percent in zip(student_ids, rate):
    print(f"Sinh vien {sid}: {percent:.2f}%")

print("\n3. Sinh vien bi canh bao hoc vu (duoi 75%)")
if warning_idx.size > 0:
    for idx in warning_idx:
        print(f"Sinh vien {idx + 1}: {rate[idx]:.2f}%")
else:
    print("Khong co sinh vien nao bi canh bao.")

print("\n4. Buoi hoc co so luong vang nhieu nhat")
print(
    f"Buoi {worst_session + 1}: {absent_count_by_session[worst_session]} sinh vien vang"
)

print("\n5. Sinh vien di hoc day du ca 8 buoi")
if full_attendance.size > 0:
    for idx in full_attendance:
        print(f"Sinh vien {idx + 1}")
else:
    print("Khong co sinh vien nao di hoc day du.")

print("\n6. Sinh vien vang tu 2 buoi lien tiep tro len")
if two_absent_in_row.size > 0:
    for idx in two_absent_in_row:
        print(f"Sinh vien {idx + 1}: {attendance[idx]}")
else:
    print("Khong co sinh vien nao vang lien tiep.")

print("\n7. Nhan xet")
avg_rate = rate.mean()
warning_count = warning_idx.size
full_count = full_attendance.size

if avg_rate >= 80 and warning_count <= 2:
    comment = "Y thuc hoc tap cua lop kha tot, ty le chuyen can nhin chung cao."
elif avg_rate >= 65:
    comment = "Y thuc hoc tap cua lop o muc trung binh, van con mot so sinh vien can duoc nhac nho."
else:
    comment = "Y thuc hoc tap cua lop chua tot, can tang cuong theo doi chuyen can."

print(f"Ti le chuyen can trung binh cua lop: {avg_rate:.2f}%")
print(f"So sinh vien bi canh bao: {warning_count}")
print(f"So sinh vien di hoc day du: {full_count}")
print("Nhan xet chung:", comment)
