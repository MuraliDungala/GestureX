class ModeManager:
    def __init__(self):
        """
        Initializes available modes
        """
        self.modes = [
            "ANALYSIS",
            "MOUSE",
            "VOLUME",
            "DRAW",
            "APP",
            "SIGN"
        ]
        self.current_mode = "ANALYSIS"

    def set_mode(self, mode):
        """
        Set active mode
        :param mode: mode name
        """
        if mode in self.modes:
            self.current_mode = mode
            return True
        return False

    def next_mode(self):
        """
        Cycle to next mode
        """
        idx = self.modes.index(self.current_mode)
        self.current_mode = self.modes[(idx + 1) % len(self.modes)]
        return self.current_mode

    def get_mode(self):
        """
        Get current active mode
        """
        return self.current_mode

    def is_mode(self, mode):
        """
        Check if current mode matches
        """
        return self.current_mode == mode
