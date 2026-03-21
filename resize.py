import cv2

# Đọc ảnh từ file
img = cv2.imread(r"D:\opencv_beginner\picture\background.jpg")

# resize ảnh về kích thước mới
#new_img = cv2.resize(img, (400, 400))
new_img = cv2.resize(img, (0, 0), fx=0.1, fy=0.1)  # resize ảnh bằng cách giảm kích thước gốc đi một nửa

# Hiển thị ảnh gốc và ảnh đã resize
cv2.imshow("Original Image", img)  # Hiển thị ảnh gốc với kích thước cửa sổ tự động
cv2.waitKey(0)  # Đợi người dùng nhấn phím và đóng cửa sổ

cv2.imshow("Resized Image", new_img)

# ảnh xoay
new_img2 = cv2.rotate(img, cv2.ROTATE_180)  # Xoay ảnh 180 độ
cv2.imshow("Rotated Image", new_img2)

# Đợi người dùng nhấn phím và đóng cửa sổ
cv2.waitKey(0)
cv2.destroyAllWindows()