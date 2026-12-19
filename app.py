import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Khởi tạo dữ liệu
du_lieu = {
    "Họ và tên": ["Thành Vinh", "Trần Bình", "Hữu Nghĩa", "Bá Phùng", "Thùy Linh",
                  "Hải Triều", "Bích Ngọc", "Phước Nguyên", "Tấn Phát", "Sỹ Cường" ],
    "Điểm chuyên cần": [9, 8, 7.5, 9.5, 8, 7, 9, 8.5, 7.5, 10],
    "Điểm giữa kỳ":    [8, 9, 7, 8.5, 8, 6, 9.5, 7.5, 8, 9],
    "Điểm cuối kỳ":    [8.5, 8.5, 7.5, 9, 7, 7.5, 8.5, 8, 8.5, 9.5]
}

df = pd.DataFrame(du_lieu)

# 2. Tính toán điểm tổng kết và xếp loại
df["Tổng kết"] = 0.2 * df["Điểm chuyên cần"] + 0.3 * df["Điểm giữa kỳ"] + 0.5 * df["Điểm cuối kỳ"]

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# --- Giao diện Streamlit ---
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Hiển thị bảng điểm chính
st.subheader("Danh sách bảng điểm sinh viên")
st.dataframe(df)

# Thống kê chung
st.subheader("Thống kê lớp học")
col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{df['Tổng kết'].mean():.2f}")
    st.metric("Số sinh viên đạt (>= 5.0)", f"{(df['Tổng kết'] >= 5).sum()} / {len(df)}")

with col2:
    sinh_vien_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
    sinh_vien_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
    st.write(f"🏆 **Điểm cao nhất:** {sinh_vien_cao_nhat['Họ và tên']} ({sinh_vien_cao_nhat['Tổng kết']:.2f})")
    st.write(f"📉 **Điểm thấp nhất:** {sinh_vien_thap_nhat['Họ và tên']} ({sinh_vien_thap_nhat['Tổng kết']:.2f})")

# Selectbox chọn sinh viên
st.subheader("Tra cứu thông tin chi tiết sinh viên")
sinh_vien_selected = st.selectbox("Chọn sinh viên để xem điểm:", df["Họ và tên"])

if sinh_vien_selected:
    info = df[df["Họ và tên"] == sinh_vien_selected].iloc[0]
    col_i1, col_i2, col_i3, col_i4, col_i5 = st.columns(5)
    col_i1.metric("Chuyên cần", f"{info['Điểm chuyên cần']}")
    col_i2.metric("Giữa kỳ", f"{info['Điểm giữa kỳ']}")
    col_i3.metric("Cuối kỳ", f"{info['Điểm cuối kỳ']}")
    col_i4.metric("Tổng kết", f"{info['Tổng kết']:.2f}")
    col_i5.metric("Xếp loại", f"{info['Xếp loại']}")

# Biểu đồ điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Họ và tên"], df["Tổng kết"], color="cornflowerblue")
ax.set_ylabel("Điểm tổng kết")
ax.set_xticklabels(df["Họ và tên"], rotation=45, ha="right")
ax.set_ylim(0, 10)
for i, v in enumerate(df["Tổng kết"]):
    ax.text(i, v + 0.1, f"{v:.2f}", ha="center", fontsize=9)
st.pyplot(fig)

# Thông tin người tạo (ở cuối trang web, chữ nhỏ)
st.markdown("---")
st.markdown("<p style='text-align: center; font-size: 12px; color: gray;'>Đặng Quốc Nguyên MSSV: 051208000869</p>", unsafe_allow_html=True)
