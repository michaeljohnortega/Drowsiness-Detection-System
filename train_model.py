from ultralytics import YOLO

model = YOLO("/Users/michaeljohnortega/Downloads/Drowsiness Detection System/runs/detect/train-3/weights/last.pt")

results = model.train(
    data="config.yaml", 
    epochs=10, 
    batch=16, 
    imgsz=640, 
    patience=2, 
    device="mps")
