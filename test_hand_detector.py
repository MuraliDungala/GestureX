import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector

def main():
    cam = Camera()
    detector = HandDetector()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=True)
        frame = detector.draw_handedness(frame, results)

        cv2.imshow("Hand Detection + Handedness", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
