product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

check = True

while check:
    menu = """
        ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật thông tin sản phẩm
    4. Xóa sản phẩm theo mã
    5. Thoát chương trình
    """
    
    print(menu)

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if choice == "":
        print("Lỗi: Lựa chọn không được để trống!")
        continue

    if not choice.isdigit():
        print("Lỗi: Lựa chọn không hợp lệ!")
        continue

    choice_int = int(choice)

    match choice_int:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống!")
            else:
                stt = 1
                print("Danh sách sản phẩm hiện tại: ")
                for item in product_list:
                    print(f"{stt}. Mã SP: {item['product_id']} | {item['product_name']:<15} | {item['price']:<8} | {item['quantity']}")
                    stt += 1
            print()
            
        case 2:
            new_product_id = input("Nhập mã sản phẩm: ").strip().upper()
            if new_product_id == "":
                print("Lỗi: Mã sản phẩm không được để trống!")
                continue

            exits_product_id = [item['product_id'] for item in product_list]

            if new_product_id in exits_product_id:
                print(f"Lỗi: Mã sản phẩm {new_product_id} bị trùng!")
                continue

            new_product_name = input("Nhập tên sản phẩm: ").strip().capitalize()
            if new_product_name == "":
                print("Lỗi: Tên sản phẩm không được để trống!")
                continue

            new_product_price = input("Nhập giá cho sản phẩm mới: ").strip()
            if new_product_price == "":
                print("Lỗi: Giá sản phẩm không được để trống!")
                continue

            if not new_product_price.isdigit():
                print("Lỗi: Giá sản phẩm phải là số nguyên!")
                continue
            
            new_product_price_int = int(new_product_price)

            if new_product_price_int <= 0:
                print("Lỗi: Giá trị sản phẩm không được nhỏ hơn hoặc bằng 0!")
                continue

            new_product_quantity = input("Nhập số lượng sản phẩm: ").strip()

            if new_product_quantity == "":
                print("Lỗi: Số lượng sản phẩm không được để trống!")
                continue
            
            if not new_product_quantity.isdigit():
                print("Lỗi: Số lượng sản phẩm phải là một số nguyên!")
                continue

            new_product_quantity_int = int(new_product_quantity)

            if new_product_quantity_int <= 0:
                print("Lỗi: Số lượng sản phẩm không hợp lệ!")
                continue

            new_product = {
                "product_id": new_product_id,
                "product_name": new_product_name,
                "price": new_product_price_int,
                "quantity": new_product_quantity_int
            }

            product_list.append(new_product)
            print(f"Đã thêm thành công sản phẩm {new_product_name}")
            print()
            
        case 3:
            if len(product_list) == 0:
                print("Lỗi: Danh sách trống, không có sản phẩm để cập nhật!")
                continue

            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            if update_id == "":
                print("Lỗi: Mã sản phẩm không được để trống!")
                continue

            exits_product_id = [item['product_id'] for item in product_list]
            if update_id not in exits_product_id:
                print("Lỗi: Không tìm thấy mã sản phẩm cần cập nhật!")
                continue
            
            update_product_name = input("Tên sản phẩm mới: ").strip().capitalize()
            if update_product_name == "":
                print("Lỗi: Tên sản phẩm không được để trống!")
                continue

            update_product_price = input("Nhập giá sản phẩm mới: ").strip()
            if update_product_price == "":
                print("Lỗi: Giá sản phẩm không được để trống!")
                continue

            if not update_product_price.isdigit():
                print("Lỗi: Giá sản phẩm phải là một số nguyên dương!")   
                continue

            update_product_price_int = int(update_product_price)

            if update_product_price_int <= 0:
                print("Lỗi: Giá sản phẩm không được nhỏ hơn hoặc bằng 0!")
                continue

            update_product_quantity = input("Nhập số lượng sản phẩm mới: ").strip()
            if update_product_quantity == "":
                print("Lỗi: Số lượng sản phẩm không được để trống!")
                continue

            if not update_product_quantity.isdigit():
                print("Lỗi: Số lượng sản phẩm phải là số nguyên dương!")
                continue

            update_product_quantity_int = int(update_product_quantity)

            if update_product_quantity_int <= 0:
                print("Lỗi: Số lượng sản phẩm phải lớn hơn 0!")
                continue

            for item in product_list:
                if item["product_id"] == update_id:
                    item["product_name"] = update_product_name
                    item["price"] = update_product_price_int
                    item["quantity"] = update_product_quantity_int
                    print(f"Đã cập nhật thành công sản phẩm {update_id}!")
                    break
            print()
            
        case 4:
            if len(product_list) == 0:
                print("Lỗi: Danh sách trống, không có sản phẩm để xóa!")
                continue

            delete_product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            if delete_product_id == "":
                print("Lỗi: Mã sản phẩm không được để trống!")
                continue
            
            exits_product_id = [item['product_id'] for item in product_list]
            if delete_product_id not in exits_product_id:
                print("Lỗi: Không tìm thấy mã sản phẩm cần xoá!")
                continue

            for i in range(len(product_list)):
                if product_list[i]['product_id'] == delete_product_id:
                    product_list.pop(i)
                    print(f"Đã xóa thành công sản phẩm {delete_product_id}")
                    break
            print()
            
        case 5:
            check = False
            print("Đã thoát chương trình!")
            
        case _:
            print("Không có lựa chọn hợp lệ!")

