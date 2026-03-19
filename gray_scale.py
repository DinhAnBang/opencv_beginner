import cv2
import numpy as np
from matplotlib import pyplot as plt

# dòng này đọc ảnh từ file 'background.jpg' và chuyển nó sang ảnh xám (grayscale)
img = cv2.imread('background.jpg', cv2.IMREAD_GRAYSCALE)
# dòng này áp dụng phép biến đổi Fourier nhanh (Fast Fourier Transform) để chuyển ảnh sang miền tần số
cv2.imshow('image', img)
# dòng này hiển thị ảnh gốc
cv2.waitKey(0)
# dong này đợi người dùng nhấn một phím bất kỳ để tiếp tục
cv2.destroyAllWindows()