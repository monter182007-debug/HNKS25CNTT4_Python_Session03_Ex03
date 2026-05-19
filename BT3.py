# Phân tích:
# Input: 
# employee_id(str) , full_name(str), department(str)
#  Output:
# Trường hợp hợp lệ: In ra màn hình "Phiếu Hồ sơ Điện tử" định dạng rõ ràng, đẹp mắt.
# rường hợp dính bẫy dữ liệu: In ra thông báo lỗi: [CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.

# Các bước làm:
# Bắt đầu vòng lặp từ 1 đến 3:
#     Bước 1: Nhập Mã NV, Họ tên, Phòng ban từ bàn phím.
#     Bước 2: Loại bỏ khoảng trắng thừa của các chuỗi vừa nhập bằng .strip()
#     Bước 3: KIỂM TRA ĐIỀU KIỆN:
#             Nếu (Mã NV sau khi strip là rỗng) HOẶC (Họ tên sau khi strip là rỗng):
#                 -> In cảnh báo lỗi.
#     Bước 4: Nếu dữ liệu hợp lệ:
#                 -> In "Phiếu Hồ sơ Điện tử" ra màn hình.
# Kết thúc vòng lặp và thông báo hoàn thành.

for i in range(1, 4):
        print(f"--- LƯỢT NHẬP LIỆU NHÂN VIÊN SỐ {i} ---")
        
        # Nhập dữ liệu đầu vào và xử lý khoảng trắng
        employee_id = input("Nhập mã nhân viên (Ví dụ: NV001): ").strip()
        full_name = input("Nhập họ và tên nhân viên: ").strip()
        department = input("Nhập phòng ban công tác: ").strip()
        
        # Kiểm tra điều kiện bẫy dữ liệu
        if not employee_id or not full_name:
            print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        else:
        # Nếu dữ liệu hợp lệ, tiến hành in Phiếu Hồ sơ 
            print(" --- PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ ----")
            print(f"  * Mã nhân viên : {employee_id}")
            print(f"  * Họ và tên   : {full_name}")
            print(f"  * Phòng ban    : {department}")