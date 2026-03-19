# Nhập thư viện NumPy để xử lý các mảng số học
import numpy as np
# Nhập thư viện OpenCV để xử lý hình ảnh và video
import cv2

# Tạo đối tượng VideoCapture để capture video từ webcam (camera 0 là camera mặc định)
cap = cv2.VideoCapture(0)

# Vòng lặp vô hạn để liên tục xử lý các frame từ video
while(True):
    # Capture frame-by-frame từ luồng video
    # ret: giá trị boolean (True nếu frame được đọc thành công, False nếu không)
    # frame: mảng NumPy chứa dữ liệu pixel của frame hiện tại
    ret, frame = cap.read()

    # Chuyển đổi frame từ định dạng màu BGR sang grayscale (xám)
    # Grayscale là ảnh đen trắng không có màu sắc
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Hiển thị frame đã chuyển đổi sang grayscale trong một cửa sổ có tên là 'frame'
    cv2.imshow('frame', gray)
    # Chờ 1 mili giây để đợi input từ bàn phím
    # & 0xFF để lấy byte thấp nhất của giá trị trả về
    # ord('q') trả về mã ASCII của ký tự 'q' (113)
    # Nếu người dùng nhấn 'q', vòng lặp sẽ break (dừng)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Giải phóng tài nguyên camera (đóng kết nối capture video)
cap.release()
# Đóng tất cả các cửa sổ OpenCV đang mở
cv2.destroyAllWindows()
