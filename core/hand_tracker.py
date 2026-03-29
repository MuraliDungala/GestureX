class HandTracker:
    def __init__(self):
        """
        Tracks hands and manages per-hand landmarks
        """
        self.tracked_hands = {}

    def update(self, frame, results):
        """
        Update tracked hands for current frame
        :param frame: BGR image
        :param results: MediaPipe results
        :return: dictionary {hand_id: landmarks}
        """
        self.tracked_hands.clear()

        if not results.multi_hand_landmarks:
            return self.tracked_hands

        h, w, _ = frame.shape

        for hand_id, hand_landmarks in enumerate(results.multi_hand_landmarks):
            landmarks = []

            for idx, lm in enumerate(hand_landmarks.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                landmarks.append([idx, cx, cy])

            self.tracked_hands[hand_id] = landmarks

        return self.tracked_hands

    def get_hand_count(self):
        """
        Return number of hands detected
        """
        return len(self.tracked_hands)

    def get_hand_landmarks(self, hand_id=0):
        """
        Get landmarks for a specific hand
        """
        return self.tracked_hands.get(hand_id, [])
