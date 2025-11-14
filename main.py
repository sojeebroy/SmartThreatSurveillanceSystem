
import cv2
import os
from datetime import datetime
from ultralytics import YOLO
import pygame
import time


MODEL_PATH = "D:/Digital Image Processing/Project/SmartThreatSurveillanceSystem/runs/detect/train2/weights/best.pt"
SAVE_DIR = "gun_detections"
CONFIDENCE_THRESHOLD = 0.6

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)


model = YOLO(MODEL_PATH)

pygame.mixer.init()
alert_sound = pygame.mixer.Sound("alert.wav")

def run_surveillance():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print(" Error: Cannot access the webcam.")
        return

    print(" Surveillance running. Press 'Q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                confidence = box.conf[0].item()

                if label.lower() == 'weapon' and confidence > CONFIDENCE_THRESHOLD:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = os.path.join(SAVE_DIR, f"weapon_{timestamp}.jpg")
                    cv2.imwrite(filename, frame)

                    print(" Weapon detected!")
                    alert_sound.play()
                    time.sleep(1)    
                        
                    print(f" Weapon Detected ({confidence:.2f}). Frame saved: {filename}")

        cv2.imshow("Smart Threat Surveillance System", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(" Exiting surveillance...")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_surveillance()
