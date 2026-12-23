import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

ds = [
    ["Nguyễn Minh Anh", 9.0, 8.0, 8.5],
    ["Tran Hoàng Nam", 8.5, 7.5, 8.0],
    ["Lê Thị Thu Hà", 10.0, 9.0, 9.5],
    ["Phạm Đức Huy", 7.5, 6.5, 7.0],
    ["Hoàng Ngọc Lan", 9.5, 8.5, 9.0],
    ["Đỗ Tuấn Kiệt", 8.0, 7.0, 7.5],
    ["Vũ Phương Thảo", 9.0, 8.0, 8.5],
    ["Bùi Quốc Bảo", 7.0, 6.0, 6.5],
    ["Đặng Khánh Linh", 8.5, 9.0, 8.0],
    ["Ngô Gia Huy", 9.5, 7.5, 8.0],
]

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

rows = []
for sv in ds:
    tong_ket = round(0.2 * sv[1] + 0.3 * sv[2] + 0.5 * sv[3], 2)
    rows.append({
        "Họ tên": sv[0],
        "Chuyên cần": sv[1],
        "Giữa kỳ": sv[2],
        "Cuối kỳ": sv[3],
        "Tổng kết": tong_ket,
        "Xếp loại": xep_loai(tong_ket),
    })

df = pd.DataFrame(rows)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

diem_tb = round(df["Tổng kết"].mean(), 2)
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f"{sv_max['Tổng kết']:.2f}", sv_max["Họ tên"])
c3.metric("Điểm thấp nhất", f"{sv_min['Tổng kết']:.2f}", sv_min["Họ tên"])
c4.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat}/{len(df)}")

st.divider()

st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"].tolist())
sv_chon = df[df["Họ tên"] == ten_chon].iloc[0]

s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("Chuyên cần", f"{sv_chon['Chuyên cần']:.2f}")
s2.metric("Giữa kỳ", f"{sv_chon['Giữa kỳ']:.2f}")
s3.metric("Cuối kỳ", f"{sv_chon['Cuối kỳ']:.2f}")
s4.metric("Tổng kết", f"{sv_chon['Tổng kết']:.2f}")
s5.metric("Xếp loại", sv_chon["Xếp loại"])

st.divider()

st.subheader("Biểu đồ điểm tổng kết")
y_pos = np.arange(len(df))
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.barh(y_pos, df["Tổng kết"], color="#4C8DF6")
ax.set_yticks(y_pos)
ax.set_yticklabels(df["Họ tên"])
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.5)

for i, v in enumerate(df["Tổng kết"]):
    ax.text(v + 0.15, i, f"{v:.2f}", va="center", fontsize=9)

plt.tight_layout()
st.pyplot(fig)

st.divider()
st.caption("Người tạo: Ngô Hoàng Bảo Ngọc — MSSV: 082308008772")
