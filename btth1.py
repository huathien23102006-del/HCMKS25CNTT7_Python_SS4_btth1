total_bill = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if (total_bill >= 500000):
    sell = total_bill * 0.1
    total_sell = total_bill - sell
else:
    total_sell = total_bill
    sell = 0

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---\n")
print("Số tiền được giảm giá: ",sell," VND")
print("Tổng tiền khách phải trả: ",total_sell," VND")