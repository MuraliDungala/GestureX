import cv2


class HUD:
    def __init__(self):
        """
        Heads-Up Display for system status & controls
        """
        self.font = cv2.FONT_HERSHEY_SIMPLEX

    def draw_mode(self, frame, mode):
        """
        Display current active mode
        """
        h, w, _ = frame.shape

        cv2.rectangle(frame, (w - 260, 10), (w - 10, 60), (40, 40, 40), -1)

        cv2.putText(
            frame,
            f"MODE: {mode}",
            (w - 250, 45),
            self.font,
            0.8,
            (0, 255, 0),
            2
        )

        return frame

    def draw_controls(self, frame):
        """
        Display control hints
        """
        h, w, _ = frame.shape

        cv2.rectangle(frame, (10, h - 110), (380, h - 10), (40, 40, 40), -1)

        controls = [
            "N : Next Mode",
            "C : Clear Drawing",
            "ESC : Exit"
        ]

        for i, text in enumerate(controls):
            cv2.putText(
                frame,
                text,
                (20, h - 80 + i * 25),
                self.font,
                0.6,
                (200, 200, 200),
                2
            )

        return frame

    def draw_status(self, frame, active=True):
        """
        Display system active status
        """
        h, w, _ = frame.shape

        color = (0, 200, 0) if active else (0, 0, 200)
        status = "SYSTEM ACTIVE" if active else "SYSTEM PAUSED"

        cv2.circle(frame, (w - 30, h - 30), 10, color, -1)

        cv2.putText(
            frame,
            status,
            (w - 220, h - 25),
            self.font,
            0.6,
            color,
            2
        )

        return frame
