import cv2
import mediapipe as mp


class LandmarkDrawer:
    def __init__(self):
        """
        Initialize MediaPipe drawing utilities
        """
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_hands = mp.solutions.hands

        # Drawing styles
        self.landmark_style = self.mp_draw.DrawingSpec(
            color=(0, 255, 0), thickness=2, circle_radius=4
        )
        self.connection_style = self.mp_draw.DrawingSpec(
            color=(255, 0, 0), thickness=2
        )

    def draw_hand_landmarks(self, frame, results):
        """
        Draw 21 landmarks and hand connections
        :param frame: BGR image
        :param results: MediaPipe hand detection results
        :return: frame with drawn landmarks
        """
        if results.multi_hand_landmarks:
            for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                # Draw landmarks & connections
                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.landmark_style,
                    self.connection_style
                )

                # Label hand index
                h, w, _ = frame.shape
                wrist = hand_landmarks.landmark[0]
                cx, cy = int(wrist.x * w), int(wrist.y * h)

                cv2.putText(
                    frame,
                    f"Hand {idx + 1}",
                    (cx - 30, cy - 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 255),
                    2
                )

        return frame
