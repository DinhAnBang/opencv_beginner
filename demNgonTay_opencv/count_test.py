import cv2
import time
import os
import hand as htm


cap = cv2.VideoCapture(0)

folderPath = "demNgonTay_opencv\Fingers"
lst = os.listdir(folderPath)
lst2 = []
for i in lst:
    # lấy đường dẫn của ảnh
    img = cv2.imread(f'{folderPath}/{i}')
    lst2.append(img)


pTime = 0

detector = htm.handDetector(detectionCon=0.75) # tạo đối tượng handDetector với độ chính xác 0.75
fingerIDs = [4, 8, 12, 16, 20] # các điểm đầu ngón tay trên bàn tay (ngón cái, trỏ, giữa, áp út, út)

while True:
    ret, frame = cap.read()
    frame = detector.findHands(frame)
    lmst = detector.findPosition(frame, draw=False) # trả về list vị trí các điểm trên bàn tay, nếu draw = True thì sẽ vẽ các điểm đó lên frame    
    print(lmst) # in ra list vị trí các điểm trên bàn tay
    fingers = []

    if len(lmst) != 0:
        
        # logic cho ngón cái ( điểm 4 là nằm bên trái hay bên phải điểm 3 tùy vào tay trái hay tay phải)
        if lmst[fingerIDs[0]][1] > lmst[fingerIDs[0]-1][1]: # nếu x của điểm 4 (đầu ngón cái) lớn hơn x của điểm 3 (đốt giữa ngón cái) thì ngón cái đang duỗi
            fingers.append(1) # ngón cái đang duỗi  
        else:
            fingers.append(0) # ngón cái đang gập
        
        # viết logic cho ngón dài
        for id in range(1, 5): # id từ 1 đến 4 vì id 0 là ngón cái
            if lmst[fingerIDs[id]][2] < lmst[fingerIDs[id]-2][2]: # nếu y của điểm 8 (đầu ngón trỏ) nhỏ hơn y của điểm 6 (đốt giữa ngón trỏ) thì ngón trỏ đang duỗi   
                fingers.append(1) # ngón trỏ đang duỗi
            else:
                fingers.append(0) # ngón trỏ đang gập
        
    
    h, w, c = lst2[fingers.count(1) - 1].shape
    frame[0:h, 0:w] = lst2[fingers.count(1) - 1]
    
    
    # vẽ hình chữ nhật show số lượng ngón tay đang duỗi
    cv2.rectangle(frame, (0, 200), (150, 400), (255, 0, 255), cv2.FILLED)
    cv2.putText(frame, str(fingers.count(1)), (30, 375), cv2.FONT_HERSHEY_SIMPLEX, 5, (255, 255, 255), 25)
    
    # show fps
    cTime = time.time() # trả về số giây kể từ 1/1/1970 đến thời điểm hiện tại 
    fps = 1 / (cTime - pTime) # tính fps
    pTime = cTime # cập nhật thời gian hiện tại cho lần tính fps tiếp theo
    
    # show fps on frame
    cv2.putText(frame, f'FPS: {int(fps)}', (150, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 1)
    
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
    
cap.release()
cv2.destroyAllWindows()