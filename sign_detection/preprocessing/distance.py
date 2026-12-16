import numpy as np


def calculate_distance(point1, point2):
    """
    Calculate Euclidean distance between two points.
    """
    difference = np.array(point1) - np.array(point2)
    return np.sqrt(np.sum(difference ** 2))
