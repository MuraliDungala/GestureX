import cv2
from utils.camera import Camera
from core.hand_detector import HandDetector
from applications.volume_control import VolumeControl

def main():
    cam = Camera()
    detector = HandDetector()
    volume = VolumeControl()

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

            volume.set_volume_by_distance(landmarks)

        cv2.imshow("Volume Control", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
