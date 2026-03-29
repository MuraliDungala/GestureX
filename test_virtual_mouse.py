import cv2
import pyautogui
from utils.camera import Camera
from core.hand_detector import HandDetector
from applications.virtual_mouse import VirtualMouse

def main():
    cam = Camera()
    detector = HandDetector()

    screen_w, screen_h = pyautogui.size()
    mouse = VirtualMouse(screen_w, screen_h)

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

            mouse.move_cursor(landmarks, w, h)
            mouse.click_if_pinch(landmarks)

        cv2.imshow("Virtual Mouse", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
