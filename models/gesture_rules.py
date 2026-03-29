class GestureRules:
    def __init__(self):
        """
        Define basic gesture labels
        """
        self.FIST = "FIST"
        self.OPEN_PALM = "OPEN_PALM"
        self.THUMBS_UP = "THUMBS_UP"
        self.UNKNOWN = "UNKNOWN"

    def recognize(self, fingers):
        """
        Recognize gesture based on finger states
        :param fingers: [Thumb, Index, Middle, Ring, Pinky]
        :return: gesture label
        """
        if len(fingers) != 5:
            return self.UNKNOWN

        # ✊ Fist: all fingers closed
        if fingers == [0, 0, 0, 0, 0]:
            return self.FIST

        # ✋ Open Palm: all fingers open
        if fingers == [1, 1, 1, 1, 1]:
            return self.OPEN_PALM

        # 👍 Thumbs Up: thumb open, others closed
        if fingers == [1, 0, 0, 0, 0]:
            return self.THUMBS_UP

        return self.UNKNOWN
