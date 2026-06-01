# ==========================================
# HỆ THỐNG KIỂM DUYỆT NỘI DUNG VIDEO TIKTOK
# ==========================================

current_username = ""
current_title = ""
current_description = ""
current_hashtags = ""

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        username = input("Nhập tên tài khoản người đăng video: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        hashtags = input("Nhập danh sách hashtag, cách nhau bởi dấu phẩy: ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        if description.strip() == "":
            print("Mô tả video không được rỗng")
            continue

        current_username = username.strip()
        current_title = title.strip().title()
        current_description = description.strip()
        current_hashtags = hashtags

        print("\n===== BÁO CÁO THỐNG KÊ VIDEO =====")
        print("Tên tài khoản:", current_username)
        print("Tiêu đề:", current_title)
        print("Mô tả:", current_description)

        print("Độ dài mô tả video:", len(current_description))

        word_count = 0
        in_word = False

        for char in current_description:
            if char != " " and not in_word:
                word_count += 1
                in_word = True
            elif char == " ":
                in_word = False

        print("Số lượng từ trong mô tả:", word_count)

        print("Danh sách hashtag sau khi chuẩn hóa:")
        hashtag_count = 0

        hashtag_parts = current_hashtags.split(",")

        for hashtag in hashtag_parts:
            clean_hashtag = hashtag.strip()

            if clean_hashtag != "":
                print(clean_hashtag)
                hashtag_count += 1

        print("Số lượng hashtag:", hashtag_count)

        print("Mô tả chữ thường:", current_description.lower())
        print("Mô tả chữ hoa:", current_description.upper())

    elif choice == 2:
        username = input("Nhập tên tài khoản TikTok: ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        original_username = username
        normalized_username = username.strip().lower()

        if not normalized_username.startswith("@"):
            normalized_username = "@" + normalized_username

        print("Tên tài khoản ban đầu:", original_username)
        print("Tên tài khoản sau khi chuẩn hóa:", normalized_username)

    elif choice == 3:
        hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

        if hashtag == "":
            print("Hashtag không được rỗng")
            continue

        if not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
            continue

        if " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
            continue

        if len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
            continue

        is_valid = True

        for char in hashtag[1:]:
            if not (char.isalnum() or char == "_"):
                is_valid = False
                break

        if not is_valid:
            print("Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            continue

        print("Hashtag hợp lệ")

        if current_hashtags.strip() == "":
            current_hashtags = hashtag
        else:
            current_hashtags = current_hashtags + ", " + hashtag

        print("Danh sách hashtag hiện tại:", current_hashtags)

    elif choice == 4:
        if current_description.strip() == "":
            print("Chưa có mô tả video. Vui lòng nhập dữ liệu ở chức năng 1 trước.")
            continue

        keyword = input("Nhập từ khóa cần tìm: ")
        replacement = input("Nhập từ khóa thay thế: ")

        if keyword.strip() == "":
            print("Từ khóa cần tìm không được rỗng")
            continue

        keyword = keyword.strip()
        replacement = replacement.strip()

        keyword_count = current_description.count(keyword)

        if keyword_count == 0:
            print("Không tìm thấy từ khóa cần tìm trong mô tả video.")
        else:
            current_description = current_description.replace(keyword, replacement)

            print("Mô tả sau khi thay thế:", current_description)
            print("Số lần từ khóa xuất hiện:", keyword_count)

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")