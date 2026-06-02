
# Input:
#   - student (dict): thông tin sinh viên gồm mã, tên và điểm các môn.
#
# Output:
#   - float: điểm trung bình của 3 môn Toán, Lý, Hóa.
#
# Mô tả luồng xử lý (Pseudocode):
#   1. Lấy điểm Toán.
#   2. Lấy điểm Lý.
#   3. Lấy điểm Hóa.
#   4. Tính tổng điểm.
#   5. Chia cho 3.
#   6. Trả về điểm trung bình.
#
# Công dụng:
#   - Được sử dụng lại trong các chức năng:
#       + Xem bảng điểm.
#       + Báo cáo thống kê.
#       + Tìm thủ khoa.
# Input:
#   - avg (float): điểm trung bình.
#
# Output:
#   - str:
#       "Giỏi"
#       "Khá"
#       "Trung bình"
#       "Yếu"
#
# Mô tả luồng xử lý (Pseudocode):
#   1. Nếu avg >= 8.0 → Giỏi.
#   2. Nếu avg >= 6.5 → Khá.
#   3. Nếu avg >= 5.0 → Trung bình.
#   4. Ngược lại → Yếu.
#   5. Trả về kết quả xếp loại.
# Input:
#   - records (list): danh sách sinh viên.
#
# Output:
#   - None (chỉ hiển thị dữ liệu ra màn hình).
#
# Mô tả luồng xử lý (Pseudocode):
#   1. Kiểm tra danh sách có rỗng không.
#   2. Nếu rỗng → thông báo không có dữ liệu.
#   3. Duyệt từng sinh viên trong danh sách.
#   4. Gọi calculate_avg() để tính điểm trung bình.
#   5. Gọi get_rank() để xác định học lực.
#   6. In thông tin sinh viên, điểm và xếp loại.
# Input:
#   - records (list): danh sách sinh viên.
#
# Output:
#   - None (cập nhật dữ liệu trực tiếp trong danh sách).
#
# Mô tả luồng xử lý (Pseudocode):
#   1. Nhập mã sinh viên.
#   2. Tìm sinh viên theo mã.
#   3. Nếu không tìm thấy → thông báo lỗi.
#   4. Nếu tìm thấy:
#       - Chọn môn học cần sửa.
#       - Nhập điểm mới.
#       - Kiểm tra điểm từ 0 đến 10.
#       - Cập nhật điểm vào danh sách.
#   5. Thông báo cập nhật thành công.
# Input:
#   - records (list): danh sách sinh viên.
#
# Output:
#   - None (hiển thị báo cáo thống kê).
#
# Mô tả luồng xử lý (Pseudocode):
#   1. Kiểm tra danh sách có rỗng không.
#   2. Đếm tổng số sinh viên.
#   3. Duyệt từng sinh viên.
#   4. Tính điểm trung bình bằng calculate_avg().
#   5. Nếu ĐTB >= 5 → tăng số lượng đỗ.
#   6. Ngược lại → tăng số lượng trượt.
#   7. Tính phần trăm đỗ và trượt.
#   8. In báo cáo thống kê.
# Tên hàm: find_valedictorian(records)
# Input:
#   - records (list): danh sách sinh viên.
# Output:
#   - None (hiển thị thông tin thủ khoa).
# Mô tả luồng xử lý (Pseudocode):
#   1. Kiểm tra danh sách có rỗng không.
#   2. Gán sinh viên đầu tiên là thủ khoa tạm thời.
#   3. Tính điểm trung bình bằng calculate_avg().
#   4. Duyệt các sinh viên còn lại.
#   5. Nếu điểm trung bình lớn hơn điểm cao nhất:
#       - Cập nhật thủ khoa mới.
#   6. In thông tin sinh viên có điểm cao nhất.


student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]
def calculate_avg(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def get_rank(avg):
    if avg >= 8.0:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, s in enumerate(records, 1):
        avg = calculate_avg(s)
        rank = get_rank(avg)
        print(f"{i}. [{s['student_id']}] {s['name']} | Toán: {s['math']} | Lý: {s['physics']} | Hóa: {s['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    s_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    student = None
    for s in records:
        if s["student_id"] == s_id:
            student = s
            break
    
    if not student:
        print(f"Không tìm thấy sinh viên mang mã {s_id} trong hệ thống")
        return

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    sub_choice = input("Lựa chọn: ")
    
    subject_map = {"1": "math", "2": "physics", "3": "chemistry"}
    subject_name_map = {"1": "Toán", "2": "Lý", "3": "Hóa"}
    
    if sub_choice not in subject_map:
        print("Môn học không hợp lệ")
        return

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))
            if 0 <= new_score <= 10:
                key = subject_map[sub_choice]
                student[key] = new_score
                print(f">> Đã cập nhật điểm {subject_name_map[sub_choice]} của sinh viên '{student['name']}' thành {new_score}")
                break
            else:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên")
        return
    
    total = len(records)
    pass_count = 0
    fail_count = 0
    
    for s in records:
        if calculate_avg(s) >= 5.0:
            pass_count += 1
        else:
            fail_count += 1
            
    pass_percent = (pass_count / total) * 100
    fail_percent = (fail_count / total) * 100
    
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên (Chiếm {fail_percent:.2f}%)")
    print("----------------------")

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên")
        return
    
    best_student = records[0]
    max_avg = calculate_avg(best_student)
    
    for s in records[1:]:
        current_avg = calculate_avg(s)
        if current_avg > max_avg:
            max_avg = current_avg
            best_student = s
            
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print(" Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa")
    print("--------------------------")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")
    
    choice = input("Chọn chức năng (1-5): ")
    
    if choice == "1":
        display_grades(student_records)
    elif choice == "2":
        update_student_score(student_records)
    elif choice == "3":
        generate_report(student_records)
    elif choice == "4":
        find_valedictorian(student_records)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")