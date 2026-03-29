import math


class LandmarkUtils:
    def __init__(self):
        """
        Finger tip landmark indices (MediaPipe)
        """
        self.finger_tips = [4, 8, 12, 16, 20]
        self.finger_pips = [2, 6, 10, 14, 18]

    def fingers_up(self, landmarks):
        """
        Determine which fingers are open or closed
        :param landmarks: list of [id, x, y]
        :return: list [Thumb, Index, Middle, Ring, Pinky]
        """
        fingers = []

        if len(landmarks) == 0:
            return fingers

        # ---- Thumb (special case: x-axis comparison) ----
        # Right hand assumption (works well for most cases)
        if landmarks[self.finger_tips[0]][1] > landmarks[self.finger_pips[0]][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # ---- Other 4 fingers (y-axis comparison) ----
        for i in range(1, 5):
            if landmarks[self.finger_tips[i]][2] < landmarks[self.finger_pips[i]][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers
