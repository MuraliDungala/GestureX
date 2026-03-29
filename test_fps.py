import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.fps import FPSCounter

def main():
    cam = Camera()
    detector = HandDetector()
    fps_counter = FPSCounter()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, _ = detector.detect_hands(frame)
        fps = fps_counter.update()
        frame = fps_counter.display(frame, fps)

        cv2.imshow("FPS Test", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
