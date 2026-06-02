# PHÂN TÍCH LỖI 
# Lỗi 1: Truyền sai thứ tự tham số khi gọi hàm
#   calculate_final_price(100000, 15000, 0.1)
#   -> discount nhận 15000 thay vì 0.1, shipping_fee nhận 0.1 thay vì 15000
#   -> Công thức: 100000 - (100000 * 15000) + 0.1 = số âm khổng lồ

# Lỗi 2: Dùng print(total) thay vì return total trong hàm
#   -> Hàm không trả về giá trị, mặc định trả về None
#   -> order_total = None -> final_payment = None + 5000 -> TypeError


# Sửa
def calculate_final_price(price, discount, shipping_fee):
    # Tính tổng tiền: giá gốc trừ giảm giá, cộng phí ship
    total = price - (price * discount) + shipping_fee
    # Dùng return để trả kết quả về cho nơi gọi hàm
    return total


# Đơn hàng mua áo thun: giá 100000, giảm 10% (0.1), phí ship 15000
# Truyền đúng thứ tự: price=100000, discount=0.1, shipping_fee=15000
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói
final_payment = order_total + 5000

# In ra 1 dòng duy nhất theo yêu cầu
print("Khách hàng cần thanh toán:", final_payment)