import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.motion_tracker import MotionTracker

def main():
    cam = Camera()
    detector = HandDetector()
    motion = MotionTracker()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=False)

        if results.multi_hand_landmarks:
            h, w, _ = frame.shape
            landmarks = []

            for idx, lm in enumerate(results.multi_hand_landmarks[0].landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                landmarks.append([idx, cx, cy])

            dx, dy = motion.update(hand_id=0, landmarks=landmarks)

            cv2.putText(
                frame,
                f"dx: {dx}, dy: {dy}",
                (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

        cv2.imshow("Hand Motion Tracking", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
