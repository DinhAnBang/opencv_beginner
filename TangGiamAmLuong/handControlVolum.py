import cv2
import time
import hand as htm
import numpy as np

cap = cv2.VideoCapture(0)
pTime=0
detector = htm.handDetector(detectionCon=0.7) # detectionCon: độ tin cậy của việc phát hiện bàn tay, giá trị từ 0 đến 1, càng cao thì càng chính xác nhưng có thể bỏ sót bàn tay

from pycaw.pycaw import AudioUtilities
device = AudioUtilities.GetSpeakers()
volume = device.EndpointVolume
print(f"Audio output: {device.FriendlyName}")
print(f"- Muted: {bool(volume.GetMute())}")
print(f"- Volume level: {volume.GetMasterVolumeLevel()} dB")
print(f"- Volume range: {volume.GetVolumeRange()[0]} dB - {volume.GetVolumeRange()[1]} dB")

minVol = volume.GetVolumeRange()[0] # giá trị âm lượng tối thiểu, thường là -65 dB
maxVol = volume.GetVolumeRange()[1] # giá trị âm lượng tối đa, thường

while True:
    ret, frame = cap.read()
    
    # phát hiện bàn tay trong khung hình
    frame = detector.findHands(frame) # trả về khung hình đã được phát hiện bàn tay
    lmList = detector.findPosition(frame, draw=False) # trả về danh sách các vị trí của các điểm trên bàn tay, mỗi điểm có 3 giá trị: id, x, y
    
    if len(lmList) != 0:
        x1, y1 = lmList[4][1], lmList[4][2] # lấy vị trí của điểm 4 (ngón cái) trong danh sách lmList, x là tọa độ x, y là tọa độ y
        x2, y2 = lmList[8][1], lmList[8][2] # lấy vị trí của điểm 8 (ngón trỏ) trong danh sách lmList, x là tọa độ x, y là tọa độ y
        
        # vẽ đường thẳng nối giữa điểm 4 và điểm 8
        cv2.circle(frame, (x1, y1), 15, (255, 0, 255), -1) # vẽ hình tròn tại điểm 4
        cv2.circle(frame, (x2, y2), 15, (255, 0, 255), -1) # vẽ hình tròn tại điểm 8
        cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 255), 3) # vẽ đường thẳng nối giữa điểm 4 và điểm 8
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2 # tính tọa độ trung điểm giữa điểm 4 và điểm 8
        cv2.circle(frame, (cx, cy), 15, (255, 0, 255), -1) # vẽ hình tròn tại trung điểm giữa điểm 4 và điểm 8
        
        # chiều dài của đường thẳng nối giữa điểm 4 và điểm 8
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 # tính chiều dài của đường thẳng nối giữa điểm 4 và điểm 8 bằng công thức Pythagorean
        # đọ dài rơi vào khoảng 50 đến 300, ta sẽ map nó về khoảng 0 đến 100 (giá trị âm lượng)
        
        
        vol = np.interp(length, [25, 230], [minVol, maxVol]) # map chiều dài của đường thẳng nối giữa điểm 4 và điểm 8 về khoảng giá trị âm lượng từ minVol đến maxVol
        volBar = np.interp(length, [25, 230], [400, 150]) # map chiều dài của đường thẳng nối giữa điểm 4 và điểm 8 về khoảng giá trị y của hình chữ nhật để hiển thị mức âm lượng
        volPer = np.interp(length, [25, 230], [0, 100]) # map chiều dài của đường thẳng nối giữa điểm 4 và điểm 8 về khoảng giá trị phần trăm âm lượng từ 0 đến 100
        volume.SetMasterVolumeLevel(vol, None)

        
        if(length < 25):
            cv2.circle(frame, (cx, cy), 15, (0, 255, 0), -1) # vẽ hình tròn tại trung điểm giữa điểm 4 và điểm 8 với màu xanh lá cây nếu chiều dài nhỏ hơn 50
        
        cv2.rectangle(frame, (50, 150), (100, 400), (0, 255, 0), 3) # vẽ hình chữ nhật để hiển thị mức âm lượng
        cv2.rectangle(frame, (50, int(volBar)), (100, 400), (0, 255, 0), cv2.FILLED) # vẽ hình chữ nhật để hiển thị mức âm lượng với chiều cao được map từ chiều dài của đường thẳng nối giữa điểm 4 và điểm 8
        cv2.putText(frame, f'{int(volPer)} %', (40, 450), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3) # hiển thị giá trị âm lượng dưới dạng phần trăm
        volBar = np.interp(length, [50, int(volBar)], [400, 150]) # map chiều dài của đường thẳng nối giữa điểm 4 và điểm 8 về khoảng giá trị y của hình chữ nhật để hiển thị mức âm lượng
        
    
    cTime=time.time()  # trả về số giây, tính từ 0:0:00 ngày 1/1/1970 theo giờ  utc , gọi là(thời điểm bắt đầu thời gian)
    fps=1/(cTime-pTime) # tính fps Frames per second - đây là  chỉ số khung hình trên mỗi giây
    pTime=cTime
    # show fps lên màn hình, fps hiện đang là kiểu float , ktra print(type(fps))
    cv2.putText(frame, f"FPS: {int(fps)}",(150,70),cv2.FONT_HERSHEY_PLAIN,3,(255,0,0),3)
    
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    

cap.release()
cv2.destroyAllWindows()