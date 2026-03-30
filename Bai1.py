import numpy as np


scores = np.array([
    [8.0, 7.5, 8.5, 7.0],
    [6.5, 6.0, 7.0, 6.5],
    [9.0, 8.5, 9.0, 8.5],
    [5.0, 5.5, 6.0, 5.5],
    [7.5, 7.0, 8.0, 7.5],
    [4.5, 5.0, 5.5, 5.0],
    [8.5, 9.0, 8.0, 9.0],
    [6.0, 6.5, 6.0, 6.5],
    [7.0, 7.5, 7.0, 8.0],
    [9.5, 9.0, 9.5, 9.0]
])

weights = np.array([0.1, 0.2, 0.3, 0.4])
student_ids = np.arange(1, scores.shape[0] + 1)


def classify(score):
    if score >= 8.5:
        return "A"
    if score >= 7.0:
        return "B"
    if score >= 5.5:
        return "C"
    return "D"


final_score = scores @ weights
rank_idx = np.argsort(final_score)[::-1]
top3 = rank_idx[:3]
low_component = np.any(scores < 5.0, axis=1)
z_final_exam = (scores[:, 3] - scores[:, 3].mean()) / scores[:, 3].std()
grades = np.array([classify(score) for score in final_score])

max_idx = np.argmax(final_score)
min_idx = np.argmin(final_score)
passed_idx = np.where(final_score >= 7.0)[0]
warning_component_idx = np.where(low_component)[0]

print("=== BAI 1: PHAN TICH DIEM HOC PHAN ===")
print("Ma tran diem:")
print(scores)

print("\n1. Thong tin du lieu")
print("Shape:", scores.shape)
print("So chieu (ndim):", scores.ndim)
print("Kieu du lieu (dtype):", scores.dtype)

print("\n2. Diem tong ket")
for sid, score in zip(student_ids, final_score):
    print(f"Sinh vien {sid}: {score:.2f}")

print("\n3. Xep loai")
for sid, grade in zip(student_ids, grades):
    print(f"Sinh vien {sid}: {grade}")

print("\n4. Sinh vien co diem cao nhat va thap nhat")
print(f"Cao nhat: Sinh vien {max_idx + 1} - {final_score[max_idx]:.2f}")
print(f"Thap nhat: Sinh vien {min_idx + 1} - {final_score[min_idx]:.2f}")

print("\n5. Sinh vien co diem tong ket tu 7.0 tro len")
if passed_idx.size > 0:
    for idx in passed_idx:
        print(f"Sinh vien {idx + 1}: {final_score[idx]:.2f}")
else:
    print("Khong co sinh vien nao dat tu 7.0 tro len.")

print("\n6. Sinh vien co it nhat mot thanh phan duoi 5.0")
if warning_component_idx.size > 0:
    for idx in warning_component_idx:
        print(f"Sinh vien {idx + 1}: {scores[idx]}")
else:
    print("Khong co sinh vien nao co thanh phan duoi 5.0.")

print("\n7. Xep hang diem tong ket giam dan va top 3")
for rank, idx in enumerate(rank_idx, start=1):
    print(f"Hang {rank}: Sinh vien {idx + 1} - {final_score[idx]:.2f}")

print("Top 3 sinh vien:")
for idx in top3:
    print(f"Sinh vien {idx + 1} - {final_score[idx]:.2f}")

print("\n8. Chuan hoa cot diem cuoi ky theo Z-score")
for sid, z_value in zip(student_ids, z_final_exam):
    print(f"Sinh vien {sid}: {z_value:.2f}")

std_final_exam = scores[:, 3].std()
if std_final_exam >= 1.2:
    comment = "Diem cuoi ky phan hoa kha ro giua cac sinh vien."
elif std_final_exam >= 0.7:
    comment = "Diem cuoi ky co muc do phan hoa trung binh."
else:
    comment = "Diem cuoi ky it phan hoa, cac muc diem kha gan nhau."

print("Nhan xet:", comment)
