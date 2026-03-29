import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.fps_counter import FPSCounter
from ui.overlay import Overlay


def main():
    cam = Camera()
    detector = HandDetector()
    fps_counter = FPSCounter()
    overlay = Overlay()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=True)

        fps = fps_counter.update()
        hand_count = (
            len(results.multi_hand_landmarks)
            if results.multi_hand_landmarks
            else 0
        )

        frame = overlay.draw(
            frame,
            fps=fps,
            gesture="TEST_OVERLAY",
            mode="ANALYSIS",
            hand_count=hand_count
        )

        cv2.imshow("Test Overlay", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()


if __name__ == "__main__":
    main()
