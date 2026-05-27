cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    choice = input("""
===========================================
      SHOPEE CART MANAGEMENT SYSTEM
===========================================
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
===========================================
Mời bạn chọn chức năng (1-5): """)
    match choice:
        case '1':
            print('============================= CHI TIẾT GIỎ HÀNG =============================')
            print(' SST | Mã SP | Tên sản phẩm              | SL | Đơn Giá         | Thành tiền ')
            print('-----------------------------------------------------------------------------')
            for i, value in enumerate(cart_items):
                print (f' {i+1:<3} | {value[0]:<5} | {value[1]:<25} | {value[2]:<2} | {value[3]:<15} | {value[2]*value[3]}')
            print('-----------------------------------------------------------------------------')
            
            total_quantity = sum(item[2] for item in cart_items)
            total_bill = sum(item[2]* item[3] for item in cart_items)
            
            print(f'==> tổng số lượng sản phẩm: {total_quantity}')
            print(f'==> TỔNG TIỀN THANH TOÁN: {total_bill}đ')
        case '2':
            find_id = input('nhập mã sản phẩm cần tìm/thêm: ')
            found = False
            
            for i, value in enumerate(cart_items):
                if value[0] == find_id:
                    found = True
                    print('sản phẩm đã tồn tại, vui lòng cập nhật số lượng')
                    item_increase = int(input('nhập số lượng thêm vào giỏ: '))
                    if item_increase < 0:
                        print('sản phẩm thêm vào không thể nhỏ hơn 0 ')
                    else:
                        value[2] += item_increase
                        print('thêm sản phẩm thành công !')
                        break
            if not found:
                print('sản phẩm chưa tồn tại, vui lòng thêm sản phẩm')       
                update_name = input('nhập tên sản phẩm: ')
                update_quantity = int(input('nhập số lượng sản phẩm: '))
                if update_quantity <= 0 :
                    print(' Số lượng phải > 0 ')
                update_price = int(input('nhập đơn giá sản phẩm: '))
                if update_price <=0: 
                    print("đơn giá phải ≥ 0")
                    
                cart_items.append([find_id, update_name, update_quantity, update_price])
                print('cập nhật thành công!')
        case '3':
            update_id = input('Nhập mã sản phẩm cần cập nhật số lượng: ')
            found = False

            for item in cart_items:
                if item[0] == update_id:
                    found = True
                    print(f"Sản phẩm '{item[1]}' hiện có số lượng: {item[2]}")
                    new_quantity = int(input('Nhập số lượng mới: '))

                    if new_quantity <= 0:
                        print('Số lượng phải lớn hơn 0.')
                    else:
                        item[2] = new_quantity
                        print('Cập nhật số lượng thành công.')
                    break

            if not found:
                print('Mã sản phẩm không tồn tại trong giỏ hàng.')
        case '4':
            delete_id = input('Nhập mã sản phẩm cần xóa: ')
            found = False

            for item in cart_items:
                if item[0] == delete_id:
                    found = True
                    cart_items.remove(item)
                    print(f"Đã xóa sản phẩm '{item[1]}' khỏi giỏ hàng.")
                    break

            if not found:
                print('Mã sản phẩm không tồn tại trong giỏ hàng.')

        case '5':
            print('chào em nhó !!!')
            break
        case _:
            print('lựa chọn không hợp lệ !!')
            
