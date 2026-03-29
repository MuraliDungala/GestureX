import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.drawing_utils import LandmarkDrawer

def main():
    cam = Camera()
    detector = HandDetector()
    drawer = LandmarkDrawer()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=False)
        frame = drawer.draw_hand_landmarks(frame, results)

        cv2.imshow("Hand Skeleton", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
