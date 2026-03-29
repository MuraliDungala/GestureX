import cv2
import numpy as np


class DrawingBoard:
    def __init__(self, frame_w, frame_h, brush_thickness=5):
        """
        Initialize drawing canvas
        """
        self.canvas = np.zeros((frame_h, frame_w, 3), dtype=np.uint8)
        self.brush_thickness = brush_thickness
        self.prev_x, self.prev_y = None, None

    def draw(self, landmarks):
        """
        Draw using index finger tip
        :param landmarks: list of [id, x, y]
        """
        if not landmarks:
            self.prev_x, self.prev_y = None, None
            return

        # Index finger tip (id = 8)
        x, y = landmarks[8][1], landmarks[8][2]

        if self.prev_x is None or self.prev_y is None:
            self.prev_x, self.prev_y = x, y
            return

        # Draw line on canvas
        cv2.line(
            self.canvas,
            (self.prev_x, self.prev_y),
            (x, y),
            (0, 255, 0),
            self.brush_thickness
        )

        self.prev_x, self.prev_y = x, y

    def overlay(self, frame):
        """
        Overlay drawing canvas on frame
        """
        return cv2.add(frame, self.canvas)

    def clear(self):
        """
        Clear the canvas
        """
        self.canvas[:] = 0
