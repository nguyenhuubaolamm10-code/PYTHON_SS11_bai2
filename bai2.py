# Code sau khi sửa
# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

# Dictionary employee gồm những key nào?
# employee gồm có 4 key là "employee_id", "full_name", "department", "status"

# Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# vì dictionary không thể truy cập phần tử bằng index

# Dictionary có truy cập phần tử bằng index giống list không?
# Dictionary không có truy cập phần tử bằng index 

# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# câu lệnh để lấy mã nhân viên "NV001" là employee["employee_id"]

# Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
# vì key "name" không tồn tại trong dictionary

# Key đúng để lấy họ tên nhân viên là gì?
# key đúng để lấy họ tên nhân viên là "full_name"

# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
# vì key "employee_status" không tồn tại trong dictionary trạng thái nhân viên được lưu ở key "status"

# Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Muốn cập nhật trạng thái nhân viên, cần dùng key "status"

# Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
# vì dictionary không có phương thức append()

# Dictionary có phương thức append() không?
# Dictionary không có phương thức append()

# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh employee["base_salary"] = 15000000

# Vì sao dòng sau gây lỗi?
# del employee["team"]
# vì key "team" không tồn tại trong dictionary employee

# Muốn xóa thông tin phòng ban, cần dùng key nào?
# Muốn xóa thông tin phòng ban, cần dùng key "department"