import numpy as np
import pickle
import os


class SignClassifier:
    def __init__(self, model_path=None):
        """
        Initialize sign classifier
        :param model_path: path to trained ML model (optional)
        """
        self.model = None
        self.model_path = model_path

        if model_path and os.path.exists(model_path):
            self.load_model(model_path)

    def extract_features(self, landmarks):
        """
        Convert landmarks into feature vector
        :param landmarks: list of [id, x, y]
        :return: flattened numpy array
        """
        if not landmarks:
            return None

        features = []
        for _, x, y in landmarks:
            features.extend([x, y])

        return np.array(features).reshape(1, -1)

    def predict(self, landmarks):
        """
        Predict sign using ML model (if available)
        :param landmarks: list of [id, x, y]
        :return: sign label
        """
        features = self.extract_features(landmarks)

        if features is None:
            return "UNKNOWN"

        # 🔹 If ML model is loaded
        if self.model:
            return self.model.predict(features)[0]

        # 🔹 Fallback (no ML model yet)
        return "UNTRAINED"

    def load_model(self, model_path):
        """
        Load trained ML model from file
        """
        with open(model_path, "rb") as f:
            self.model = pickle.load(f)
        print("✅ Sign classifier model loaded")

    def is_model_loaded(self):
        """
        Check if ML model is available
        """
        return self.model is not None
