import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from core.gesture_interpreter import GestureInterpreter

def main():
    cam = Camera()
    detector = HandDetector()
    interpreter = GestureInterpreter()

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

            data = interpreter.interpret(0, landmarks)

            cv2.putText(
                frame,
                f"Gesture: {data['gesture']}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Gesture Interpreter", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
