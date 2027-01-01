import cv2

cap = cv2.VideoCapture("data/raw/match.mp4")

success, frame = cap.read()

if success:
    cv2.imwrite("data/raw/frame.jpg", frame)
    print("Frame saved successfully")
    print("Frame dimensions:", frame.shape)
else:
    print("Could not read the video")

cap.release()