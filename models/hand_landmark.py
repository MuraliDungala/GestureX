import cv2
import mediapipe as mp


class HandLandmarkModel:
    def __init__(
        self,
        static_mode=False,
        max_hands=2,
        detection_confidence=0.7,
        tracking_confidence=0.6
    ):
        """
        Initialize MediaPipe Hands landmark model
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=static_mode,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

    def process(self, frame):
        """
        Process a frame and detect hand landmarks
        :param frame: BGR image
        :return: MediaPipe results
        """
        if frame is None:
            return None

        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)

        return results
