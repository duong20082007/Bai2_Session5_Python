# Vì sao Chi nhánh 1 hiển thị đúng là 83 học viên?
# Lúc này chương trình mới khởi chạy, cái "túi" total_students đang hoàn toàn trống rỗng. 
# Khi lặp qua các lớp của Chi nhánh 1, nó cộng dồn chính xác được 83 học viên. Kết thúc vòng lặp của Chi nhánh 1, total_students = 83

# Vì sao Chi nhánh 2 đúng là 60 nhưng hệ thống lại hiển thị 143?
# Khi vòng lặp ngoài chuyển nhịp sang duyệt Chi nhánh 2, hệ thống không hề có lệnh nào yêu cầu làm trống cái "túi" total_students. 
# Nó vẫn đang chứa nguyên con số 83. Khi bạn nhập thêm 60 học viên của Chi nhánh 2, chương trình tiếp tục cộng nhồi vào: 83 + 60 = 143 học viên

# Vì sao Chi nhánh 3 đúng là 97 nhưng hệ thống lại hiển thị 240?
# Tương tự, con số rác 143 từ Chi nhánh 2 bị mang sang tận Chi nhánh 3. 
# Khi bạn cộng thêm 97 học viên mới, chương trình làm phép toán: 143 + 97 = 240 học viên

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    total_students = 0 
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")