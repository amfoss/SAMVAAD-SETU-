import numpy as np


def normalize_landmarks(landmarks):
    """
    Normalize 21 hand landmarks relative to the wrist.
    Input shape: (21, 3)
    """
    landmarks = np.array(landmarks, dtype=np.float32)

    if landmarks.shape != (21, 3):
        raise ValueError("Expected 21 landmarks with 3 coordinates each")

    wrist = landmarks[0].copy()
    normalized = landmarks - wrist

    scale = np.max(np.abs(normalized[:, :2]))

    if scale == 0:
        return normalized

    return normalized / scale
