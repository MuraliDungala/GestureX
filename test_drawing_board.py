import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from applications.drawing_board import DrawingBoard

def main():
    cam = Camera()
    detector = HandDetector()

    frame = cam.read_frame()
    h, w, _ = frame.shape
    board = DrawingBoard(w, h)

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        frame, results = detector.detect_hands(frame, draw=True)

        if results.multi_hand_landmarks:
            landmarks = []
            for idx, lm in enumerate(results.multi_hand_landmarks[0].landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                landmarks.append([idx, cx, cy])

            board.draw(landmarks)

        frame = board.overlay(frame)
        cv2.imshow("Air Drawing Board", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):  # clear canvas
            board.clear()
        elif key == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
