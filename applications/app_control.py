import pyautogui
import time


class AppControl:
    def __init__(self, cooldown=0.7):
        """
        Initialize app control using keyboard shortcuts
        :param cooldown: delay between actions (seconds)
        """
        self.last_action_time = 0
        self.cooldown = cooldown

        pyautogui.FAILSAFE = False

    def _can_trigger(self):
        """
        Prevent repeated triggers
        """
        current_time = time.time()
        if current_time - self.last_action_time > self.cooldown:
            self.last_action_time = current_time
            return True
        return False

    def execute(self, gesture):
        """
        Map gesture to keyboard shortcut
        :param gesture: recognized gesture string
        """
        if not self._can_trigger():
            return

        # ✊ Fist → Pause
        if gesture == "FIST":
            pyautogui.press("space")   # Works for YouTube, VLC, PPT
            print("Action: PAUSE")

        # ✋ Open Palm → Play
        elif gesture == "OPEN_PALM":
            pyautogui.press("space")
            print("Action: PLAY")

        # 👍 Thumbs Up → Next
        elif gesture == "THUMBS_UP":
            pyautogui.press("right")
            print("Action: NEXT")
