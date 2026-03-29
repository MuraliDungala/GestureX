class MotionTracker:
    def __init__(self):
        """
        Stores previous landmark positions for motion tracking
        """
        self.prev_positions = {}

    def update(self, hand_id, landmarks):
        """
        Compute displacement (dx, dy) for a hand
        :param hand_id: index of hand (0, 1, ...)
        :param landmarks: list of [id, x, y]
        :return: dx, dy (accumulated motion)
        """
        if not landmarks:
            return 0, 0

        # Use wrist (id = 0) for motion tracking (more stable than one finger)
        curr_x, curr_y = landmarks[0][1], landmarks[0][2]

        # First frame for this hand
        if hand_id not in self.prev_positions:
            self.prev_positions[hand_id] = (curr_x, curr_y)
            return 0, 0

        prev_x, prev_y = self.prev_positions[hand_id]

        dx = curr_x - prev_x
        dy = curr_y - prev_y

        # Update previous position
        self.prev_positions[hand_id] = (curr_x, curr_y)

        # Minor amplification (1.2x) to match lower wave thresholds
        return dx * 1.2, dy * 1.2

    def reset(self):
        """
        Reset stored positions (useful when mode changes)
        """
        self.prev_positions.clear()
