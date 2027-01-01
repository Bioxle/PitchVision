from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.predict(
    source="data/raw/test_clip.mp4",
    classes=[0, 32],
    conf=0.3,
    save=True,
    stream=False,
    project="outputs",
    name="detection"
)