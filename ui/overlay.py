import cv2


class Overlay:
    def __init__(self):
        """
        Overlay utility for on-screen display
        """
        self.font = cv2.FONT_HERSHEY_SIMPLEX

    def draw(
        self,
        frame,
        fps=0,
        gesture="NONE",
        mode="ANALYSIS",
        hand_count=0
    ):
        """
        Draw overlay information on frame
        """
        # Background panel (semi-transparent look)
        cv2.rectangle(frame, (10, 10), (360, 140), (0, 0, 0), -1)

        # FPS
        cv2.putText(
            frame,
            f"FPS: {fps}",
            (20, 40),
            self.font,
            0.7,
            (0, 255, 0),
            2
        )

        # Gesture name
        cv2.putText(
            frame,
            f"Gesture: {gesture}",
            (20, 70),
            self.font,
            0.7,
            (255, 255, 0),
            2
        )

        # Active mode
        cv2.putText(
            frame,
            f"Mode: {mode}",
            (20, 100),
            self.font,
            0.7,
            (0, 200, 255),
            2
        )

        # Hand count
        cv2.putText(
            frame,
            f"Hands: {hand_count}",
            (20, 130),
            self.font,
            0.7,
            (255, 150, 150),
            2
        )

        return frame
