class SignLanguageRecognizer:
    def __init__(self):
        """
        Basic rule-based sign recognizer
        """
        self.signs = {
            "A": [0, 0, 0, 0, 0],
            "B": [0, 1, 1, 1, 1],
            "C": "CURVED_HAND",   # special rule
            "HELLO": "WAVE"      # motion-based
        }
        self.motion_history = []  # Track motion over multiple frames
        self.motion_max_frames = 10
        self.wave_detected = False
        self.wave_counter = 0

    def recognize(self, fingers, dx=0, dy=0):
        """
        Recognize basic signs
        :param fingers: [Thumb, Index, Middle, Ring, Pinky]
        :param dx: hand movement in x direction (pixels)
        :param dy: hand movement in y direction (pixels)
        :return: sign label
        """
        if not fingers or len(fingers) != 5:
            self.motion_history.clear()
            return "UNKNOWN"

        # ✊ A → closed fist
        if fingers == [0, 0, 0, 0, 0]:
            self.motion_history.clear()
            self.wave_detected = False
            return "A"

        # ✋ B → four fingers open, thumb closed
        if fingers == [0, 1, 1, 1, 1]:
            self.motion_history.clear()
            self.wave_detected = False
            return "B"

        # 🤏 C → semi-open curved hand (approximation) & HELLO detection
        if fingers == [1, 1, 1, 1, 1]:
            # Track motion history for wave detection
            self.motion_history.append((dx, dy))
            if len(self.motion_history) > self.motion_max_frames:
                self.motion_history.pop(0)
            
            # Detect wave pattern: large horizontal motion, small vertical
            # MUCH LOWER threshold: only 15 pixels (was 40)
            if abs(dx) > 15 and abs(dy) < 20:
                self.wave_counter += 1
                # Even lower: only need 2 consecutive frames (was 5)
                if self.wave_counter >= 2:
                    self.wave_counter = 0
                    return "HELLO"
            else:
                self.wave_counter = 0
            
            return "C"

        self.motion_history.clear()
        self.wave_detected = False
        return "UNKNOWN"
