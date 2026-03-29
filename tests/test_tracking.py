import cv2

from utils.camera import Camera
from core.hand_detector import HandDetector
from core.hand_tracker import HandTracker
from utils.motion_tracker import MotionTracker


def main():
    cam = Camera()
    detector = HandDetector()
    tracker = HandTracker()
    motion_tracker = MotionTracker()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        # Detect hands
        frame, results = detector.detect_hands(frame, draw=True)

        # Track hands
        hands = tracker.update(frame, results)
        hand_count = tracker.get_hand_count()

        # Display hand count
        cv2.putText(
            frame,
            f"Hands Detected: {hand_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        # Track motion for each hand
        for hand_id, landmarks in hands.items():
            dx, dy = motion_tracker.update(hand_id, landmarks)

            # Show motion vector
            cv2.putText(
                frame,
                f"Hand {hand_id} dx:{dx} dy:{dy}",
                (20, 80 + hand_id * 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2
            )

        cv2.imshow("Hand Tracking Test", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC
            break

    cam.release()


if __name__ == "__main__":
    main()
