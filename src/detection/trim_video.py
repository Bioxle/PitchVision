import cv2

cap = cv2.VideoCapture("data/raw/match.mp4")

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

duration = 2  # seconds
max_frames = int(fps * duration)

out = cv2.VideoWriter(
    "data/raw/test_clip.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (width, height)
)

for i in range(max_frames):
    success, frame = cap.read()

    if not success:
        break

    out.write(frame)

cap.release()
out.release()

print("Test clip saved successfully")