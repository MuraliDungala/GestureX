import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from utils.landmark_utils import LandmarkUtils
from models.gesture_rules import GestureRules
from applications.app_control import AppControl

def main():
    cam = Camera()
    detector = HandDetector()
    utils = LandmarkUtils()
    gesture_model = GestureRules()
    app = AppControl()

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
            gesture = gesture_model.recognize(fingers)

            app.execute(gesture)

            cv2.putText(
                frame,
                f"Gesture: {gesture}",
                (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Gesture App Control", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
