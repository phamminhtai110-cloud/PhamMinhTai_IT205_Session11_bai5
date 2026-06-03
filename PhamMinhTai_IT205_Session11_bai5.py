product_list = [
    {"product_id":"SP001","product_name":"Áo polo nam","price":299000,"quantity":20,"sold":5,"returned":1,"discount":0},
    {"product_id":"SP002","product_name":"Quần kaki nam","price":399000,"quantity":8,"sold":3,"returned":0,"discount":10},
    {"product_id":"SP003","product_name":"Váy công sở nữ","price":459000,"quantity":3,"sold":7,"returned":1,"discount":15}
]

while True:
    print("\n1.Xem 2.Bán 3.Đổi trả 4.Giảm giá 5.Nhập kho 6.Thoát")
    choice = input("Chọn: ")

    if choice == "1":
        for p in product_list:
            if p["quantity"] == 0:
                status = "Hết hàng"
            elif p["quantity"] <= 5:
                status = "Sắp hết hàng"
            else:
                status = "Còn hàng"

            print(p["product_id"], p["product_name"],
                  p["quantity"], p["sold"],
                  p["returned"], f'{p["discount"]}%',
                  status)

    elif choice == "2":
        product_id = input("Mã SP: ").strip().upper()

        try:
            qty = int(input("Số lượng mua: "))

            for p in product_list:
                if p["product_id"] == product_id:

                    if qty <= 0:
                        print("Số lượng không hợp lệ")
                        break

                    if qty > p["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        break

                    final_price = p["price"] * (100 - p["discount"]) / 100
                    total = final_price * qty

                    p["quantity"] -= qty
                    p["sold"] += qty

                    print("Khách thanh toán:", int(total))
                    break
            else:
                print("Không tìm thấy sản phẩm cần bán")

        except:
            print("Số lượng không hợp lệ")

    elif choice == "3":
        product_id = input("Mã SP: ").strip().upper()

        try:
            qty = int(input("Số lượng đổi trả: "))

            for p in product_list:
                if p["product_id"] == product_id:

                    if qty <= 0:
                        print("Số lượng đổi/trả không hợp lệ")
                        break

                    if qty > p["sold"]:
                        print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                        break

                    refund = p["price"] * (100 - p["discount"]) / 100 * qty

                    p["sold"] -= qty
                    p["quantity"] += qty
                    p["returned"] += qty

                    print("Hoàn tiền:", int(refund))
                    break
            else:
                print("Không tìm thấy sản phẩm cần đổi trả")

        except:
            print("Số lượng đổi/trả không hợp lệ")

    elif choice == "4":
        product_id = input("Mã SP: ").strip().upper()

        try:
            discount = int(input("Giảm giá (%): "))

            if discount < 0 or discount > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue

            for p in product_list:
                if p["product_id"] == product_id:
                    p["discount"] = discount
                    print("Cập nhật giảm giá thành công")
                    break
            else:
                print("Không tìm thấy sản phẩm")

        except:
            print("Phần trăm giảm giá không hợp lệ")

    elif choice == "5":
        product_id = input("Mã SP: ").strip().upper()

        try:
            qty = int(input("Số lượng nhập: "))

            if qty <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            for p in product_list:
                if p["product_id"] == product_id:
                    p["quantity"] += qty
                    print("Nhập kho thành công")
                    break
            else:
                print("Không tìm thấy sản phẩm")

        except:
            print("Số lượng nhập kho không hợp lệ")

    elif choice == "6":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")