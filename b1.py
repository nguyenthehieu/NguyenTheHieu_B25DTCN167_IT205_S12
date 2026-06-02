cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True: 
    print("""
    === SHOPEE CART MANAGEMENT SYSTEM ===
    1. Xem chi tiết giỏ hàng & Tính tổng tiền
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật số lượng của một sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    """)

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case '1':
            if len(cart_items) == 0:
                print("Giỏ hàng hiện đang trống.")
            else:
                print("\nChi tiết giỏ hàng:")
                total_amount = 0

                for index, item in enumerate(cart_items, start=1):
                    item_total = item["number"] * item["price"]
                    total_amount += item_total

                    print(
                        f"{index}. Mã SP: {item['id']} | "
                        f"Tên SP: {item['name']} | "
                        f"SL: {item['number']} | "
                        f"Đơn giá: {item['price']} | "
                        f"Thành tiền: {item_total}"
                    )

                print(f"\nTổng số lượng sản phẩm trong giỏ: {sum(item['number'] for item in cart_items)}")
                print(f"\nTổng tiền cần thanh toán: {total_amount}đ")
        
        case '2':
            product_id = input("Nhập mã SP: ").strip().upper()
            product_name = input("Nhập tên SP: ").strip()
            product_amount = int(input("Nhập số lượng SP: ").strip())
            product_price = int(input("Nhập đơn giá: ").strip())

            if product_amount <= 0 or product_price <= 0:
                print("Số lượng và đơn giá phải lớn hơn 0")
                continue

            for index, item in enumerate(cart_items):
                if item["id"] == product_id:
                    cart_items[index]["number"] += product_amount
                    break
                else:
                    cart_items.append({
                        "id": product_id,
                        "name": product_name,
                        "number": product_amount,
                        "price": product_price
                    })
                    break
        
        case '3':
            product_id = input("Nhập mã SP cần cập nhật: ").strip().upper()
            new_quantity = int(input("Nhập số lượng mới: ").strip())

            for index, item in enumerate(cart_items):
                if item['id'] == product_id:
                    cart_items[index]['number'] = new_quantity
                    break
                else:
                    print("Không tìm thấy sản phẩm")
                    break

        case '4':
            product_id= input("Nhập mã SP cần xóa: ").strip().upper()
            for index, item in enumerate(cart_items):
                if item['id'] == product_id:
                    del cart_items[index]
                    print("Xóa sản phẩm thành công")
                    break
                else:
                    print("Không tìm thấy sản phẩm")
                    break

        case '5': 
            print('Đã thoát chương trình')

        case _:
            print('Lựa chọn không hợp lệ')