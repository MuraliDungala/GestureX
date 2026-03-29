import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from core.hand_tracker import HandTracker

def main():
    cam = Camera()
    detector = HandDetector()
    tracker = HandTracker()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=True)

        hands = tracker.update(frame, results)
        hand_count = tracker.get_hand_count()

        cv2.putText(
            frame,
            f"Hands Detected: {hand_count}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.imshow("Hand Tracker", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
