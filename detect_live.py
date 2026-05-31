from ultralytics import YOLO
import cv2
from warning import alert

model = YOLO("/Users/michaeljohnortega/Downloads/Drowsiness Detection System/runs/detect/train-4/weights/best.pt")

cap = cv2.VideoCapture(0)

closed_eye_frames = 0
awake_eye_frames = 0

alert_system = alert()
THRESHOLD_FRAMES = 20
awake_reset_frames = 10

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    eye_closed_detected = False

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls == 1 and conf > 0.5:
                eye_closed_detected = True

    if eye_closed_detected:
        closed_eye_frames += 1
        awake_eye_frames = 0
    else:
        closed_eye_frames = 0
        awake_eye_frames += 1

    if closed_eye_frames >= THRESHOLD_FRAMES:
        alert_system.start()
    
    if awake_eye_frames >= awake_reset_frames:
        alert_system.stop()

    alert_system.update()

    annotated_frame = results[0].plot()
    cv2.imshow("Drowsiness Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()