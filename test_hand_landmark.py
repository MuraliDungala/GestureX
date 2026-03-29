import cv2
from utils.camera import Camera
from models.hand_landmark import HandLandmarkModel
import mediapipe as mp

def main():
    cam = Camera()
    model = HandLandmarkModel()
    mp_draw = mp.solutions.drawing_utils
    mp_hands = mp.solutions.hands

    while True:
        frame = cam.read_frame()
        if frame is None:
            break

        results = model.process(frame)

        if results and results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

        cv2.imshow("Hand Landmark Model", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cam.release()

if __name__ == "__main__":
    main()
