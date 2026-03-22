import cv2

cap  = cv2.VideoCapture('D:\\opencv_beginner\\picture\\video_test.mp4')
cv2.namedWindow('Frame', cv2.WINDOW_NORMAL)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    width = int(cap.get(3))
    height = int(cap.get(4))
    
    img = cv2.line(frame, (0, 0), (width, height), (0, 255, 0), 5)
    
    # vẽ hình chữ nhật
    img = cv2.rectangle(frame, (100, 100), (300, 300), (255, 0, 0), 3)
    
    # vẽ hình tròn
    img = cv2.circle(frame, (400, 400), 50, (0, 0, 255), -1)

    # Display the resulting frame
    cv2.imshow('Frame', frame)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture object and close all windows
cap.release()
cv2.destroyAllWindows()