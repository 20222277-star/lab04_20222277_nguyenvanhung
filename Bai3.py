import numpy as np


sales = np.array([
    [120, 150, 130, 140, 160],
    [125, 145, 128, 142, 158],
    [130, 155, 135, 150, 162],
    [135, 160, 140, 152, 168],
    [140, 165, 145, 155, 170],
    [138, 162, 142, 153, 169],
    [145, 170, 150, 160, 175]
])

daily_total = sales.sum(axis=1)
product_total = sales.sum(axis=0)
product_mean = sales.mean(axis=0)
new_sales = sales.astype(float).copy()
new_sales[:, [1, 4]] *= 1.08
before_total = sales.sum()
after_total = new_sales.sum()
high_days = np.where(daily_total > daily_total.mean())[0]
stable_product = np.argmin(sales.std(axis=0))

best_day = np.argmax(daily_total)
best_product = np.argmax(product_total)
product_std = sales.std(axis=0)

print("=== BAI 3: PHAN TICH DOANH THU BAN HANG ===")
print("Ma tran doanh thu:")
print(sales)

print("\n1. Tong doanh thu theo tung ngay")
for day, total in enumerate(daily_total, start=1):
    print(f"Ngay {day}: {total}")

print("\n2. Tong doanh thu va doanh thu trung binh cua tung san pham")
for product in range(sales.shape[1]):
    print(
        f"San pham {product + 1}: tong = {product_total[product]}, "
        f"trung binh = {product_mean[product]:.2f}"
    )

print("\n3. Ngay co doanh thu cao nhat va san pham ban tot nhat toan tuan")
print(f"Ngay co doanh thu cao nhat: Ngay {best_day + 1} - {daily_total[best_day]}")
print(
    f"San pham ban tot nhat: San pham {best_product + 1} - "
    f"{product_total[best_product]}"
)

print("\n4. Doanh thu moi sau khi tang 8% cho san pham 2 va 5")
print(new_sales)

print("\n5. So sanh tong doanh thu toan tuan truoc va sau dieu chinh")
print(f"Truoc dieu chinh: {before_total}")
print(f"Sau dieu chinh: {after_total:.2f}")
print(f"Muc tang: {after_total - before_total:.2f}")

print("\n6. Cac ngay co tong doanh thu lon hon muc trung binh toan tuan")
for idx in high_days:
    print(f"Ngay {idx + 1}: {daily_total[idx]}")

print("\n7. San pham co do on dinh cao nhat (do lech chuan nho nhat)")
print(
    f"San pham {stable_product + 1}: do lech chuan = "
    f"{product_std[stable_product]:.2f}"
)

print("\n8. Nhan xet")
print(
    f"San pham {best_product + 1} nen duoc uu tien ban vi co tong doanh thu cao nhat "
    f"({product_total[best_product]}) trong tuan."
)
if best_product == stable_product:
    print(
        f"Day cung la san pham co doanh thu on dinh nhat, phu hop de uu tien kinh doanh."
    )
else:
    print(
        f"Trong khi do, san pham {stable_product + 1} co muc doanh thu on dinh nhat, "
        f"phu hop de duy tri lau dai."
    )
