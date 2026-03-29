import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.landmark_utils import LandmarkUtils
from utils.motion_tracker import MotionTracker
from applications.sign_language import SignLanguageRecognizer

def main():
    cam = Camera()
    detector = HandDetector()
    utils = LandmarkUtils()
    motion = MotionTracker()
    sign_recognizer = SignLanguageRecognizer()

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=True)

        if results.multi_hand_landmarks:
            h, w, _ = frame.shape
            landmarks = []

            for idx, lm in enumerate(results.multi_hand_landmarks[0].landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                landmarks.append([idx, cx, cy])

            fingers = utils.fingers_up(landmarks)
            dx, dy = motion.update(0, landmarks)

            sign = sign_recognizer.recognize(fingers, dx, dy)

            cv2.putText(
                frame,
                f"Sign: {sign}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (255, 0, 0),
                2
            )

        cv2.imshow("Basic Sign Recognition", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
