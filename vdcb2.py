# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee[0]

# Lấy họ tên nhân viên
full_name = employee["name"]

# Cập nhật trạng thái nhân viên
employee["employee_status"] = "official"

# Thêm lương cơ bản
employee.append("base_salary", 15000000)

# Xóa phòng ban
del employee["team"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

# Dictionary employee gồm những key "employee_id", "full_name", "department", "status"
# employee_id = employee[0] gây lỗi vì giá trị trong dict không thể lấy thông qua chỉ số
# Dictionary không truy cập phần tử bằng index giống list
# Muốn lấy mã nhân viên "NV001", cần viết lệnh employee_id = employee['employee_id']
# full_name = employee["name"] gây lỗi vì không có key tên 'name'
# Key đúng để lấy họ tên nhân viên là "full_name"
# employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên vì không tồn tại key tên 'employee_status'
# Muốn cập nhật trạng thái nhân viên, cần dùng key 'status'
# employee.append("base_salary", 15000000) gây lỗi vì dict không có phương thức append
# Dictionary không phương thức append()
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh employee['base_salary'] = 15000000
# del employee["team"] gây lỗi vì không có key tên 'team'
# Muốn xóa thông tin phòng ban, cần dùng key 'department'

# Sửa code
# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee['employee_id']

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee['base_salary'] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)