import cv2

cap = cv2.VideoCapture("data/raw/match.mp4")

success, frame = cap.read()

if success:
    cv2.imwrite("data/raw/frame.jpg", frame)
    cv2.imshow("Football Frame", frame)
    cv2.waitKey(0)

cap.release()
cv2.destroyAllWindows()