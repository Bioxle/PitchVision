import cv2

cap = cv2.VideoCapture("data/raw/match.mp4")

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    cv2.imshow("Football Match", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()