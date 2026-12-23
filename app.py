
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà',
               'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],

    'Chuyên cần': [8, 9, 7, 10, 8, 6, 9, 8, 7, 10],

    'Giữa kỳ': [7, 8, 6, 9, 7, 8, 9, 7, 8, 9],

    'Cuối kỳ': [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tổng kết'] = (
    0.2 * df['Chuyên cần']
    + 0.3 * df['Giữa kỳ']
    + 0.5 * df['Cuối kỳ']
)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7:
        return 'Khá'
    elif diem >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 4. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.write("Ứng dụng quản lý điểm sinh viên")

# 5. Hiển thị bảng điểm
st.header("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 6. Thống kê
st.header("2. Thống kê kết quả học tập")

diem_tb = df['Tổng kết'].mean()
diem_cao_nhat = df['Tổng kết'].max()
diem_thap_nhat = df['Tổng kết'].min()
so_sv_dat = (df['Tổng kết'] >= 5).sum()

st.metric("Điểm trung bình lớp", round(diem_tb, 2))
st.metric("Số sinh viên đạt", int(so_sv_dat))

st.subheader("Sinh viên có điểm cao nhất")
st.write(df[df['Tổng kết'] == diem_cao_nhat])

st.subheader("Sinh viên có điểm thấp nhất")
st.write(df[df['Tổng kết'] == diem_thap_nhat])

# 7. Chọn sinh viên
st.header("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox("Chọn sinh viên:", df['Họ tên'])

sv = df[df['Họ tên'] == ten_sv].iloc[0]

st.write("Họ tên:", sv['Họ tên'])
st.write("Điểm chuyên cần:", sv['Chuyên cần'])
st.write("Điểm giữa kỳ:", sv['Giữa kỳ'])
st.write("Điểm cuối kỳ:", sv['Cuối kỳ'])
st.write("Điểm tổng kết:", sv['Tổng kết'])
st.write("Xếp loại:", sv['Xếp loại'])

# 8. Biểu đồ
st.header("4. Biểu đồ điểm tổng kết sinh viên")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df['Họ tên'], df['Tổng kết'], color='cornflowerblue')

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()

plt.tight_layout()
st.pyplot(fig)

# 9. Thông tin người tạo
st.markdown("---")
st.caption("Người thực hiện: Nguyễn Thị Thúy Duy")
st.caption("MSSV: 082308007079")
