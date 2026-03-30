import numpy as np


stock = np.array([35, 8, 12, 5, 40, 18, 7, 22, 9, 15])
min_stock = np.array([20, 15, 15, 10, 25, 20, 12, 18, 12, 15])
price = np.array([30, 25, 28, 22, 35, 20, 18, 24, 19, 21])

need_import = np.maximum(min_stock - stock, 0)
status = np.where(stock < min_stock, "Thieu hang", "Du hang")
cost = need_import * price
total_cost = cost.sum()
top3_shortage = np.argsort(need_import)[::-1][:3]
limited_need = np.clip(need_import, 0, 20)
limited_total_cost = (limited_need * price).sum()

shortage_idx = np.where(need_import > 0)[0]

print("=== BAI 4: QUAN LY TON KHO ===")
print("Ton kho hien tai:", stock)
print("Muc ton toi thieu:", min_stock)
print("Gia nhap du kien:", price)

print("\n1. Cac mat hang dang thieu so voi muc toi thieu")
if shortage_idx.size > 0:
    for idx in shortage_idx:
        print(f"Mat hang {idx + 1}: ton = {stock[idx]}, toi thieu = {min_stock[idx]}")
else:
    print("Khong co mat hang nao dang thieu.")

print("\n2. So luong can nhap them cho tung mat hang")
for idx, quantity in enumerate(need_import, start=1):
    print(f"Mat hang {idx}: can nhap {quantity}")

print("\n3. Chi phi nhap them cho cac mat hang thieu")
if shortage_idx.size > 0:
    for idx in shortage_idx:
        print(f"Mat hang {idx + 1}: chi phi = {cost[idx]}")
else:
    print("Khong phat sinh chi phi nhap them.")

print("\n4. Tong chi phi nhap hang")
print(f"Tong chi phi: {total_cost}")

print("\n5. Trang thai moi mat hang")
for idx, item_status in enumerate(status, start=1):
    print(f"Mat hang {idx}: {item_status}")

print("\n6. Ba mat hang thieu nhieu nhat")
for idx in top3_shortage:
    print(f"Mat hang {idx + 1}: thieu {need_import[idx]}")

print("\n7. So luong nhap sau khi gioi han toi da 20 don vi")
for idx, quantity in enumerate(limited_need, start=1):
    print(f"Mat hang {idx}: can nhap toi da {quantity}")

print("\n8. Tong chi phi sau khi gioi han luong nhap")
print(f"Tong chi phi moi: {limited_total_cost}")

print("\n9. Nhan xet")
shortage_count = shortage_idx.size
if shortage_count >= 5:
    comment = "Kho dang thieu hut kha nhieu mat hang, can bo sung som de tranh gian doan ban hang."
elif shortage_count >= 3:
    comment = "Kho co muc thieu hut trung binh, nen uu tien nhap cac mat hang thieu nhieu truoc."
else:
    comment = "Kho chi thieu mot vai mat hang, muc do thieu hut khong qua nghiem trong."

print(f"So mat hang dang thieu: {shortage_count}")
print("Nhan xet chung:", comment)
