# Input:
# - Chuỗi mã vạch raw_batch
# - Lựa chọn menu (1-4)
# - 2 ký tự cuối Serial cần tra cứu
#
# Xử lý:
# - Tách dữ liệu bằng ";" và "-"
# - Chuẩn hóa dữ liệu (xóa khoảng trắng, chuyển chữ hoa)
# - Kiểm tra Serial hợp lệ bằng isdigit()
# - Thống kê số sản phẩm hợp lệ
# - Tra cứu theo 2 ký tự cuối của Serial
#
# Output:
# - Hiển thị dữ liệu gốc
# - In báo cáo kiểm kê và kết quả tra cứu

# PSEUDOCODE
# Hiển thị menu
# Nhận lựa chọn người dùng
# 1 -> In dữ liệu gốc
# 2 -> Giải mã, kiểm tra Serial và in báo cáo
# 3 -> Tra cứu theo đuôi Serial
# 4 -> Thoát chương trình
# Khác -> Báo lỗi và hiển thị lại menu

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "
products = raw_batch.split(";")

while True:
    print('\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====')
    print('1. Hiển thị chuỗi mã vạch gốc')
    print('2. Giải mã, làm sạch và in báo cáo kiểm kê')
    print('3. Tra cứu nhanh đuôi Serial')
    print('4. Thoát chương trình')
    choice = input('Nhập lựa chọn của bạn (1-4): ')

    match choice:
        case '1':
            print(raw_batch)
        case '2':
            total_products = 0
            valid_products = 0

            print(f"{'MÃ SP':<12}{'XUẤT XỨ':<10}{'NĂM SX':<10}{'SERIAL':<10}{'TRẠNG THÁI'}")
            print("-" * 55)

            for product in products:
                data = product.strip().upper().split("-")

                if len(data) != 4:
                    continue
            
                product_name = data[0].strip()
                country_code = data[1].strip().upper()
                year = '20' + data[2].strip()
                product_serial = data[3].strip()

                total_products += 1

                if product_serial.isdigit():
                    status = 'Hợp lệ'
                    valid_products += 1
                else:
                    status = "Không hợp lệ"

                print(
                        f"{product_name:<12}"
                        f"{country_code:<10}"
                        f"{year:<10}"
                        f"{product_serial:<10}"
                        f"{status}")

            print("-" * 55)
            print(f"Đã giải mã thành công {valid_products} sản phẩm hợp lệ / Tổng số {total_products} sản phẩm.")
        case '3':
            find_serial = input('Nhập 2 số cuối serial để tìm: ').strip()

            found = False

            for product in products:
                data = product.strip().upper().split("-")

                if len(data) != 4:
                    continue
            
                product_name = data[0].strip()
                country_code = data[1].strip().upper()
                year = '20' + data[2].strip()
                product_serial = data[3].strip()  

                if product_serial[-2:] == find_serial:
                    print("\nSản phẩm tìm thấy:")
                    print(f"Mã SP   : {product_name}")
                    print(f"Xuất xứ : {country_code}")
                    print(f"Năm SX  : {year}")
                    print(f"Serial  : {product_serial}")

                    found = True
            
            if not found:
                print('Sản phẩm không tìm thấy')

        case '4':
            print('Đóng kiểm tra kho. Chào tạm biệt!')
            break
        case _:
            print('Chức năng không tồn tại, vui lòng nhập số từ 1-4!')