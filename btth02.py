# ==============================================================================
# 1. PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP (HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA SẢN PHẨM SHOPEE)
# ==============================================================================
#
# --- PHÂN TÍCH INPUT/OUTPUT ---
# - Input:
#   + choice: Lựa chọn chức năng từ menu người dùng (Kiểu chuỗi - str).
#   + shop_name: Tên shop bán hàng (Kiểu chuỗi - str).
#   + product_name: Tên sản phẩm đăng tải (Kiểu chuỗi - str).
#   + disc: Mô tả chi tiết sản phẩm (Kiểu chuỗi - str).
#   + category: Danh mục ngành hàng sản phẩm (Kiểu chuỗi - str).
#   + keywords: Chuỗi từ khóa tìm kiếm phân tách bởi dấu phẩy (Kiểu chuỗi - str).
#   + new_voucher: Mã giảm giá mới cần kiểm tra tính hợp lệ (Kiểu chuỗi - str).
#   + search: Từ khóa cần tìm kiếm trong mô tả sản phẩm (Kiểu chuỗi - str).
#   + replace: Từ khóa dùng để thay thế từ khóa cũ (Kiểu chuỗi - str).
#
# - Output:
#   + Giao diện menu CLI tương tác (1-5).
#   + Chức năng 1: Báo cáo thống kê chi tiết sản phẩm (Độ dài mô tả, tên sản phẩm viết hoa 
#     chữ cái đầu, danh mục viết thường, số lượng từ khóa tìm kiếm sau khi bóc tách).
#   + Chức năng 2: Tên shop chuẩn hóa định dạng viết thường, nối bằng dấu '-' và thêm tiền tố 'shop-'.
#   + Chức năng 3: Thông báo trạng thái hợp lệ của mã giảm giá hoặc lý do lỗi cụ thể.
#   + Chức năng 4: Số lượng từ khóa xuất hiện và chuỗi mô tả mới sau khi được thay thế thành công.
#
# --- ĐỀ XUẤT GIẢI PHÁP ---
# - Khai báo và khởi tạo giá trị chuỗi rỗng mặc định ban đầu cho các biến quản lý dữ liệu 
#   (`shop_name`, `disc`) ở ngay đầu chương trình nhằm đảm bảo các chức năng chạy độc lập, 
#   ngăn chặn hoàn toàn lỗi sập hệ thống (NameError) khi người dùng truy cập thẳng vào chức năng 2 và 4.
# - Quản lý chương trình bằng vòng lặp vô hạn `while True` và cấu trúc rẽ nhánh `match-case` 
#   để xử lý lựa chọn chức năng, đảm bảo hệ thống không bị crash khi nhập sai.
# - Sử dụng phương thức `.strip()` để làm sạch khoảng trắng hai đầu của dữ liệu nhập vào.
# - Sử dụng phương thức `.title()` để viết hoa chữ cái đầu của tên sản phẩm.
# - Sử dụng phương thức `.lower()` để chuyển danh mục và tên shop thành chữ thường.
# - Sử dụng phương thức `.replace(" ", "-")` để đổi khoảng trắng giữa các từ thành dấu gạch ngang.
# - Sử dụng phương thức `.startswith()` để kiểm tra tiền tố "shop-" của tên shop hoặc tiền tố "SALE" của voucher.
# - Sử dụng toán tử kiểm tra `in` và phương thức `.count()` để đếm từ khóa trước khi 
#   sử dụng phương thức `.replace()` nhằm cập nhật lại nội dung chuỗi mô tả chính xác.
# - Áp dụng cấu trúc `if-elif-else` tuần tự để kiểm tra các bẫy dữ liệu rỗng và các điều kiện 
#   ràng buộc của mã giảm giá (khoảng trắng, độ dài, viết hoa toàn bộ bằng `.isupper()`, chữ số bằng `.isalnum()`).
#
# --- THIẾT KẾ THUẬT TOÁN (LUỒNG CHƯƠNG TRÌNH) ---
# - Bước 1: Khởi tạo giá trị chuỗi rỗng cho các biến dữ liệu cốt lõi ngoài vòng lặp.
# - Bước 2: Khởi động vòng lặp vô hạn và in giao diện menu trực quan.
# - Bước 3: Nhận lựa chọn từ người dùng thông qua biến `choice`.
# - Bước 4: Kiểm tra giá trị của `choice`:
#   + Nếu choice == "1": Nhập các biến shop_name, product_name, disc, category, keywords -> 
#     Kiểm tra tên shop rỗng và mô tả rỗng -> Tách chuỗi từ khóa bằng .split(", ") -> 
#     Xuất kết quả phân tích dữ liệu sản phẩm lên console.
#   + Nếu choice == "2": Kiểm tra nếu shop_name rỗng thì yêu cầu người dùng chạy chức năng 1. 
#     Ngược lại, thực hiện chuẩn hóa viết thường, thay khoảng trắng thành dấu '-' -> 
#     Kiểm tra nếu chưa có tiền tố "shop-" thì cộng chuỗi vào phía trước -> In kết quả.
#   + Nếu choice == "3": Nhập new_voucher -> Kiểm tra tuần tự các điều kiện ràng buộc 
#     của voucher -> Nếu hợp lệ thì cộng dồn chuỗi vào biến voucher_list.
#   + Nếu choice == "4": Kiểm tra nếu disc rỗng thì yêu cầu người dùng chạy chức năng 1. 
#     Ngược lại, nhập chuỗi search và replace -> Kiểm tra nếu search có trong disc thì 
#     đếm số lần xuất hiện trước bằng .count(), sau đó thay thế bằng .replace() -> In kết quả mới.
#   + Nếu choice == "5": In thông báo thoát và gọi lệnh `break` để chấm dứt vòng lặp.
#   + Các trường hợp khác: In thông báo lựa chọn không hợp lệ và quay lại menu ban đầu.
#
# ==============================================================================
# 2. TRIỂN KHAI CODE PYTHON
# ==============================================================================

shop_name = ""
disc = ""
voucher_list = ""

while True:
    print("+===========================================================+\n" \
          "|       HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA SẢN PHẨM SHOPEE       |\n" \
          "+===========================================================+\n" \
          "|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê         |\n" \
          "|  2. Chuẩn hóa tên Shop                                    |\n" \
          "|  3. Kiểm tra mã giảm giá hợp lệ                           |\n" \
          "|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm      |\n" \
          "|  5. Thoát chương trình                                    |\n" \
          "+===========================================================+\n" \
    )
    choice = (input("> Mời bạn chọn chức năng (1-5): "))
    
    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ").strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue
                
            product_name = input("Nhập tên sản phẩm: ").strip().title()
            
            disc = input("Nhập mô tả sản phẩm: ").strip()
            if disc == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
                
            category = input("Nhập danh mục sản phẩm: ").strip().lower()
            keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
            keywords_standard = keywords.split(", ")
            keywords_list = ", ".join(keywords_standard)

            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {disc}")
            print(f"Độ dài mô tả sản phẩm: {len(disc)}")
            print(f"Danh mục sản phẩm sau khi chuẩn hóa: {category}")
            print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {keywords_list}")
            print(f"Số lượng từ khóa tìm kiếm: {len(keywords.split(', '))}")
            print(f"Mô tả sản phẩm chuyển sang chữ thường: {disc.lower()}")
            print(f"Mô tả sản phẩm chuyển sang chữ hoa: {disc.upper()}")
            
        case "2":
            if shop_name == "":
                print("Chưa có dữ liệu tên Shop. Vui lòng chạy chức năng 1 trước.")
                continue
                
            shop_clean = shop_name.lower().replace(" ", "-")
            if not shop_clean.startswith("shop-"):
                shop_clean = "shop-" + shop_clean
                
            print(f"Tên shop ban đầu: {shop_name}")
            print(f"Tên shop sau khi được chuẩn hóa: {shop_clean}")

        case "3":
            new_voucher = input("Nhập mã giảm giá cần kiểm tra: ")
            
            if new_voucher == "":
                print("Mã giảm giá không được rỗng")
            elif " " in new_voucher:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(new_voucher) < 6 or len(new_voucher) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not new_voucher.isupper():
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif not new_voucher.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif not new_voucher.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ")
                if voucher_list == "":
                    voucher_list = new_voucher
                else:
                    voucher_list += ", " + new_voucher
                print(f"Danh sách mã giảm giá hiện tại: {voucher_list}")
                
        case "4":
            if disc == "":
                print("Chưa có dữ liệu mô tả sản phẩm để tìm kiếm. Vui lòng chạy chức năng 1 trước.")
                continue
                
            search = input("Nhập từ khóa cần tìm: ")
            replace = input("Nhập từ khóa thay thế: ")
            if search in disc:
                print(f"Số lần xuất hiện của từ khóa: {disc.count(search)}")
                disc = disc.replace(search, replace)
                print(f"Mô tả sau khi thay thế: {disc}")
            else:
                print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm.")
                
        case "5":
            print("Thoát chương trình!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")