from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.predict(
    source="data/raw/frame.jpg",
    conf=0.1,
    classes=[0, 32]
)

results[0].show()