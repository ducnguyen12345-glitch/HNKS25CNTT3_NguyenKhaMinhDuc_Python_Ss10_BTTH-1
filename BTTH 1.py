# '''

# Input: Người dùng nhập chọn chức năng
#     Chức năng 2: Hệ thống yêu cầu người dùng nhập: 
# - Mã sản phẩm
# - Tên sản phẩm
# - Số lượng
# - Đơn giá.

#     Chức năng 3: Người dùng nhập Mã sản phẩm và Số lượng mới cần thay đổi.

#     Chức năng 4: Người dùng nhập Mã sản phẩm muốn xóa.

# Output: Hiển thị Menu chức năng
#     Hiển thị kết quả của các chức năng đã thực hiện
#     - thêm hoặc sửa, nếu người dùng nhập số lượng <= hoặc đơn giá < 0: 
#     print => Hệ thống phải báo lỗi và không thực hiện thao tác.
#     - Nếu nhập mã sản phẩm không có trong giỏ, hệ thống phải thông báo:
#     => Mã sản phẩm không tồn tại trong giỏ hàng.
#     - Nhập lựa chọn không phải số từ 1-5 hoặc nhập chữ.
#     => 
# '''

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    choice = input('''
    =========================================  
          SHOPEE CART MANAGEMENT SYSTEM
    =========================================
    1. Xem chi tiêt giỏ hàng & Tính tổng tiên
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật sô lượng của một sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    =========================================
    Mời bạn chọn chức năng (1-5): ''')
    print()

    if not choice.isdigit():
        print('Vui lòng chọn đúng chức năng 1-4!')
        continue

    match choice:
        case '1':
            print('-- Chi tiết giỏ hàng --')
            print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên SP':<30} | {'SL':<5} | {'Thành tiền':<20}")
            print('-' * 68)

            total_quantity = 0
            total_price = 0

            for i, item in enumerate(cart_items, start=1):
                print(f'{i:<4} | {item[0]:<6} | {item[1]:<30} | {item[2]:<5} | {item[3]:<20}')
                total_quantity += item[2]

                total_price+= (item[2] * item[3])

            print('-' * 68)

            print(f'=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}')
            print(f'=> TỔNG TIỀN THANH TOÁN {total_price}đ')

        case '2':
            id_product = input('Nhập mã sp: ').strip().upper()
            name_product = input('Nhập tên sp: ').strip()
            quantity = int(input('Nhập số lượng: ').strip())
            price = int(input('Nhập đơn giá: ').strip())

            if quantity <= 0 or price < 0:
                print('Không thực hiên thao tác do dl ko hợp lệ. Vui lòng nhập lại!')
                continue

            found = False

            for i, item in enumerate(cart_items):               
                if id_product == item[0]:
                    item[2]+=quantity
                    found = True
                    print('Đã cộng dồn sl sp')
                    break
            
            if found == False:    
                cart_items.append([id_product, name_product, quantity, price])
                print('Đã thêm sp mới vào giỏ!')
            
        case '3':
            id_product = input('Nhập mã sp cần cập nhật: ').strip().upper()
            new_quantity = int(input('Nhập số lượng mới: ').strip())

            found = False

            for item in cart_items:
                if id_product == item[0]:
                    item[2] = new_quantity
                    found = True

                    print('Cập nhật số lượng thành công!')
                    break

            if found == False:
                print('Mã sản phẩm không tồn tại trong giỏ hàng.')

        case '4':
            id_product = input('Nhập mã sp cần xóa: ').strip().upper()

            found = False

            for item in cart_items:

                if id_product == item[0]:
                    cart_items.remove(item)
                    found = True

                    print('Xóa sản phẩm thành công!')
                    break

            if found == False:
                print('Mã sản phẩm không tồn tại trong giỏ hàng.')

        case '5':
            print('Thoát chương trình!')
            break

        case _:
            print('Chức năng ko hợp lệ. Vui lòng nhập lại!')