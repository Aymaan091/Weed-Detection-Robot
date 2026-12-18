import os
os.environ["OMP_NUM_THREADS"] = "4"

from detector import load_detector
import cv2
import time

# GPIO (Pi 5 compatible)
from gpiozero import PWMOutputDevice, DigitalOutputDevice


# -------------------------
# MOTOR SETUP (Motor B)
# -------------------------
BIN1 = DigitalOutputDevice(27)
BIN2 = DigitalOutputDevice(26)
PWMB = PWMOutputDevice(18)

def motor_forward():
    BIN1.on()
    BIN2.off()
    PWMB.value = 0.7

def motor_stop():
    BIN1.off()
    BIN2.off()
    PWMB.value = 0


# -------------------------
# LOAD MODEL
# -------------------------
model = load_detector()

# -------------------------
# CAMERA SETUP
# -------------------------
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

frame_count = 0
stop_until = 0

print("🚀 Weed detection + motor started")

# -------------------------
# MAIN LOOP
# -------------------------
while True:

    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # skip frames for speed
    if frame_count % 2 != 0:
        continue

    start = time.time()

    results = model(frame, imgsz=416, conf=0.5)

    # check detection
    weed_found = len(results[0].boxes) > 0

    # motor logic
    if weed_found:
        print("🌱 Weed detected → stopping motor")
        stop_until = time.time() + 5

    if time.time() < stop_until:
        motor_stop()
    else:
        motor_forward()

    # FPS
    fps = 1 / (time.time() - start)

    annotated = results[0].plot()

    cv2.putText(annotated,
                f"FPS:{int(fps)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                2)

    cv2.imshow("Weed Detection + Motor", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# -------------------------
# CLEANUP
# -------------------------
motor_stop()
cap.release()
cv2.destroyAllWindows()

