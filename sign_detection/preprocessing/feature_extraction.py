
import numpy as np

def calculate_distance(point1, point2):
    difference = point1 - point2
    distance = np.sqrt(np.sum(difference ** 2))
    return distance


def extract_features(landmarks):

    features = []

    features.append(calculate_distance(landmarks[4], landmarks[8]))
    features.append(calculate_distance(landmarks[8], landmarks[12]))
    features.append(calculate_distance(landmarks[12], landmarks[16]))
    features.append(calculate_distance(landmarks[16], landmarks[20]))
    features.append(calculate_distance(landmarks[0], landmarks[12]))

    return np.array(features, dtype=np.float32)


if __name__ == "__main__":
    sample_landmarks = np.random.rand(21, 3)

    result = extract_features(sample_landmarks)

    print("Extracted Features:")
    print(result)
    print("Shape:", result.shape)
