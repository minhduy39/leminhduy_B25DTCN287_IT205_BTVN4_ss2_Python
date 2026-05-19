# Phân tích Input / Output
# Dữ liệu đầu vào (Input):
#   - age (Tuổi): Kiểu số nguyên (int).
#   - systolic_bp (Huyết áp tâm thu): Kiểu số nguyên (int).
#   - blood_sugar (Đường huyết): Kiểu số nguyên (int).

# Dữ liệu đầu ra (Output):
#   - Hợp lệ & Đạt chuẩn: Xuất thông báo "ĐỦ ĐIỀU KIỆN PHẪU THUẬT".
#   - Không đạt chuẩn y khoa: Xuất thông báo "TỪ CHỐI PHẪU THUẬT" kèm lý do cụ thể bị trượt.
#   - Bẫy dữ liệu (Edge Case): Xuất cảnh báo "Dữ liệu nhập vào không hợp lệ" và dừng xử lý ngay lập tức nếu phát hiện chỉ số âm.

# Bảng so sánh
# Tiêu chí so sánh           | Gp 1: Gộp điều kiện | Gp2: Điều kiện lồng nhau
# Độ ngắn của code           | Rất ngắn gọn        | Dài dòng hơn
# Độ phức tạp khi đọc code   | Thấp                | Cao
# Giá trị y khoa             | Kém chi tiết        | Cực kì chi tiết

# [THIẾT KẾ GIẢI PHÁP - NESTED IF]:
# - Đoạn mã áp dụng mô hình điều kiện lồng nhau để tối ưu hóa giá trị y khoa,
#   chỉ rõ lý do từ chối phẫu thuật một cách chi tiết nhất cho đội ngũ y bác sĩ.

print("HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT ĐIỆN TỬ")
age = int(input("Nhập Tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập Huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập chỉ số Đường huyết (mg/dL): "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ!")
    exit()

print("KẾT QUẢ SÀNG LỌC TIỀN PHẪU")
if age < 75:
    if 90 <= systolic_bp <= 140:
        if blood_sugar < 150:
            print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
            print("Bệnh nhân đáp ứng hoàn hảo mọi chỉ số sinh hiệu tiền phẫu.")
        else:
            print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
            print("Đường huyết vượt ngưỡng an toàn.")
    else:
        print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Huyết áp tâm thu nằm ngoài phạm vi cho phép.")
else:
    print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
    print("Bệnh nhân vượt quá tuổi mổ.")
