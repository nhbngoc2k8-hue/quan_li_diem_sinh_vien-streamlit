import matplotlib.pyplot as plt
import numpy as np

# 1. Tạo frame:
tieude = ["Ho va tên:", "Điem chuyen cần:", "Điểm giua kì:", "Điểm cuối kì:"]
sv1 = ["Nguyễn Minh Anh", 9.0, 8.0, 8.5]
sv2 = ["Tran Hoàng Nam", 8.5, 7.5, 8.0]
sv3 = ["Lê Thị Thu Hà", 10.0, 9.0, 9.5]
sv4 = ["Phạm Đức Huy", 7.5, 6.5, 7.0]
sv5 = ["Hoàng Ngọc Lan", 9.5, 8.5, 9.0]
sv6 = ["Đỗ Tuấn Kiệt", 8.0, 7.0, 7.5]
sv7 = ["Vũ Phương Thảo", 9.0, 8.0, 8.5]
sv8 = ["Bùi Quốc Bảo", 7.0, 6.0, 6.5]
sv9 = ["Đặng Khánh Linh", 8.5, 9.0, 8.0]
sv10 = ["Ngô Gia Huy", 9.5, 7.5, 8.0]
ds = [sv1, sv2, sv3, sv4, sv5, sv6, sv7, sv8, sv9, sv10]

# 2. Tính điểm tổng kết và xếp loại:
def tinh(sv):
    for i in range(4):
        print(tieude[i], sv[i])

    diem = round(0.2 * sv[1] + 0.3 * sv[2] + 0.5 * sv[3], 2)
    print("Điểm tổng kết:", diem)
    if diem >= 8.5:
        print("Xep loại: Gioi")
    elif diem >= 7.0:
        print("Xếp loại: Khá")
    elif diem >= 5.0:
        print("Xep loại: Trung bình")
    else:
        print("Xếp loại: Yếu")

for item in ds:
    tinh(item)
    print(" **********")

# 3. Thống kê:
ds_diem = [round(0.2 * sv[1] + 0.3 * sv[2] + 0.5 * sv[3], 2) for sv in ds]

diem_tb_lop = round(sum(ds_diem) / len(ds_diem), 2)
diem_max = max(ds_diem)
diem_min = min(ds_diem)
sv_max = ds[ds_diem.index(diem_max)][0]
sv_min = ds[ds_diem.index(diem_min)][0]
so_sv_dat = sum(1 for d in ds_diem if d >= 5.0)

print("Điem tong ket trung binh cua lop:", diem_tb_lop)
print("Sinh vien điem cao nhat:", sv_max, "-", diem_max)
print("Sinh vien điểm thấp nhất:", sv_min, "-", diem_min)
print("Số sinh viên đạt (>= 5.0):", so_sv_dat)

# 4. Vẽ biểu đồ (Yêu cầu 5):
ten_sv = [sv[0] for sv in ds]
y_pos = np.arange(len(ten_sv))

fig, ax = plt.subplots(figsize=(9, 4.8))
ax.barh(y_pos, ds_diem, color="#4C8DF6")
ax.set_yticks(y_pos)
ax.set_yticklabels(ten_sv)
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.5)

for i, v in enumerate(ds_diem):
    ax.text(v + 0.15, i, f"{v:.2f}", va="center", fontsize=9)

plt.tight_layout()
plt.savefig("bieu_do_yeu_cau_5.png", dpi=150)
st.markdown("---")
st.caption("Người tạo: Ngô Hoàng Bảo Ngọc — MSSV: 082308008772")
