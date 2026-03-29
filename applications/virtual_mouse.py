import pyautogui
import math

class VirtualMouse:
    def __init__(self, screen_w, screen_h, smoothening=7):
        """
        Initialize virtual mouse
        """
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.smoothening = smoothening

        self.prev_x = 0
        self.prev_y = 0

        pyautogui.FAILSAFE = False

    def move_cursor(self, landmarks, frame_w, frame_h):
        """
        Move cursor using index finger
        :param landmarks: list of [id, x, y]
        """
        if not landmarks:
            return

        # Index finger tip (id = 8)
        x, y = landmarks[8][1], landmarks[8][2]

        # Convert camera coords → screen coords
        screen_x = self.screen_w * x / frame_w
        screen_y = self.screen_h * y / frame_h

        # Smooth movement
        curr_x = self.prev_x + (screen_x - self.prev_x) / self.smoothening
        curr_y = self.prev_y + (screen_y - self.prev_y) / self.smoothening

        pyautogui.moveTo(curr_x, curr_y)

        self.prev_x, self.prev_y = curr_x, curr_y

    def click_if_pinch(self, landmarks, threshold=40):
        """
        Perform click when thumb & index finger pinch
        """
        if not landmarks:
            return

        # Thumb tip (4) & Index tip (8)
        x1, y1 = landmarks[4][1], landmarks[4][2]
        x2, y2 = landmarks[8][1], landmarks[8][2]

        distance = math.hypot(x2 - x1, y2 - y1)

        if distance < threshold:
            pyautogui.click()
