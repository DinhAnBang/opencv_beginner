    import cv2  # Nhập thư viện OpenCV để xử lý hình ảnh

    # 1. Đọc hình ảnh gốc và hình mẫu (template) cần tìm
    # Đọc ảnh lớn nơi chúng ta muốn tìm kiếm
    image = cv2.imread("background.jpg") 

    # Hiển thị ảnh gốc
    print("BƯỚC 1: Ảnh gốc được tải")
    cv2.imshow("Step 1 - Original Image", image)
    cv2.waitKey(0)  # Nhấn phím bất kỳ để tiếp tục

    # Đọc ảnh mẫu Waldo và chuyển sang thang độ xám (tham số 0) để đồng bộ với bước xử lý sau
    waldo = cv2.imread("WALDO.jpg", 0) 

    # Hiển thị template
    print("BƯỚC 2: Template Waldo (ảnh mẫu cần tìm)")
    cv2.imshow("Step 2 - Waldo Template", waldo)
    cv2.waitKey(0)  # Nhấn phím bất kỳ để tiếp tục

    # 2. Tiền xử lý: Chuyển ảnh gốc sang thang độ xám (Grayscale)
    # Việc so khớp trên ảnh xám giúp tăng tốc độ xử lý và chính xác hơn trong một số trường hợp
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Hiển thị ảnh xám
    print("BƯỚC 3: Ảnh được chuyển sang thang độ xám (Grayscale)")
    cv2.imshow("Step 3 - Grayscale Image", gray)
    cv2.waitKey(0)  # Nhấn phím bất kỳ để tiếp tục

    # 3. Thực hiện so khớp mẫu (Template Matching)
    # Sử dụng phương thức TM_CCOEFF để tìm sự tương quan giữa ảnh mẫu và ảnh gốc
    result = cv2.matchTemplate(gray, waldo, cv2.TM_CCOEFF)

    # Hiển thị kết quả template matching (heatmap)
    print("BƯỚC 4: Kết quả Template Matching - độ tương quan tại mỗi pixel")
    result_normalized = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX)
    result_normalized = result_normalized.astype('uint8')
    result_colored = cv2.applyColorMap(result_normalized, cv2.COLORMAP_JET)
    cv2.imshow("Step 4 - Template Matching Result (Heatmap)", result_colored)
    cv2.waitKey(0)  # Nhấn phím bất kỳ để tiếp tục

    # 4. Xác định vị trí khớp nhất
    # Hàm minMaxLoc trả về giá trị thấp nhất, cao nhất và tọa độ của chúng trong kết quả
    # Với TM_CCOEFF, vị trí có giá trị max_val chính là vị trí khớp nhất
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # In ra tọa độ góc trên bên trái của Waldo được tìm thấy
    print(f"BƯỚC 5: Waldo được tìm thấy tại vị trí: {max_loc}")
    print(f"Độ tương quan tối đa: {max_val}")

    # 5. Xác định vùng bao quanh đối tượng tìm được
    top_left = max_loc  # Điểm bắt đầu (góc trên bên trái)

    # Tính toán góc dưới bên phải để vẽ hình chữ nhật
    # Ở đây mã gốc đang fix cứng kích thước 50x50. 
    # Bạn có thể dùng waldo.shape để lấy kích thước thật của ảnh mẫu: bottom_right = (top_left[0] + w, top_left[1] + h)
    bottom_right = (top_left[0] + 50, top_left[1] + 50)

    # 6. Hiển thị kết quả trực quan
    # Vẽ một hình chữ nhật màu xanh lam (255, 0, 0) với độ dày đường viền là 5
    cv2.rectangle(image, top_left, bottom_right, (255, 0, 0), 5)

    # Hiển thị cửa sổ hình ảnh đã được đánh dấu
    print("BƯỚC 6: Ảnh cuối cùng với Waldo được tô màu (hình chữ nhật xanh lam)")
    cv2.imshow("Finding Waldo Result", image)

    # Chờ người dùng nhấn một phím bất kỳ trước khi đóng cửa sổ
    cv2.waitKey(0)

    # 7. Lưu kết quả và dọn dẹp
    # Lưu ảnh đã vẽ hình chữ nhật ra một tệp mới
    cv2.imwrite("Finding-Waldo/WaldoBeach2.jpg", image)

    # Đóng tất cả các cửa sổ OpenCV đang mở để giải phóng bộ nhớ
    cv2.destroyAllWindows()