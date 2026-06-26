"""
1.Khi gửi yêu cầu get đến địa chỉ getstudent fasstapi sẽ nhận yêu cầu và kiểm tra endpoint nào phù hợp để xử lý,sau đó fastapi sẽ gọi hàm get_student()
bên trong hàm sẽ xử lý yêu cầu cụ thể là lấy dữ liệu từ students sau đó sử dụng str để chuyển toàn bộ danh sách thành chuỗi ký tự
2.Vì str không phải là cấu trúc chuẩn để frontend và backend trao đổi dữ liệu một cách dễ dàng,nếu để là str thì frondend khi hiển thị dữ liệu rất khó xử lý
3.
"""
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/getStudents")
def get_students():
    return {'Danh sách sinh viên':students}