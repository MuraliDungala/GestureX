import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from models.sign_classifier import SignClassifier

def main():
    cam = Camera()
    detector = HandDetector()
    classifier = SignClassifier()   # no model yet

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

            sign = classifier.predict(landmarks)

            cv2.putText(
                frame,
                f"ML Sign: {sign}",
                (20, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 255),
                2
            )

        cv2.imshow("Sign Classifier", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
