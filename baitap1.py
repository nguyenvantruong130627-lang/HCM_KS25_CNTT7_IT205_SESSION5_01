branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print(result)

# Lỗi vì duyệt các tháng trước rồi mới tới chi nhánh
# mỗi tháng được duyệt sẽ phải nhận dữ liệu doanh thu tháng đó
# Vậy đổi ngược lại vòng lặp ngoài để chạy theo chi nhánh bên trong theo tháng để mỗi chi nhánh sẽ nhập các tháng doanh thu theo yêu cầu