employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

print(f"Mã nhân viên: {employee['employee_id']}")
print(f"Họ và tên nhân viên: {employee['full_name']}")

# Cập nhật trạng thái nhân viên 
employee["status"] = "official"

# Thêm thông tin vào dict
employee["base_salary"] = 15000000

employee.pop("department")

print(f"Thông tin sau khi được xử lý: {employee}")