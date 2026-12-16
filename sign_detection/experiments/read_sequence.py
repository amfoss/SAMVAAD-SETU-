import numpy as np

# Load saved sequence
data = np.load("test_sequence.npy")

# Display information
print("Sequence shape:", data.shape)

# Display first frame
print("\nFirst frame:")
print(data[0])

# Display first landmark of first frame
print("\nFirst landmark:")
print(data[0][0])

# Display one coordinate
print("\nX coordinate:")
print(data[0][0][0])
