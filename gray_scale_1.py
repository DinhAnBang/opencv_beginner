import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("background.jpg", cv2.IMREAD_GRAYSCALE)

plt.imshow(img, cmap="gray", interpolation="bicubic")
plt.xticks([]), plt.yticks([])  # ẩn trục x và y
plt.plot(
    [50, 100, 150], [80, 120, 160], "ro"
)  # vẽ các điểm đỏ tại các tọa độ (50,80), (100,120), (150,160)
plt.show()
