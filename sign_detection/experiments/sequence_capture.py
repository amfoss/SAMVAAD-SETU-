
import cv2
import mediapipe as mp
import numpy as np
import time

mp_hands = mp.solutions.hands
mp_pose = mp.solutions.pose
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

pose = mp_pose.Pose(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

sequence = []
capturing = False
frame_count = 0

while True:

    success, img = cap.read()

    if not success:
        print("Cannot access webcam")
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    hand_results = hands.process(img_rgb)
    pose_results = pose.process(img_rgb)

    left_hand = np.zeros((21, 3), dtype=np.float32)
    right_hand = np.zeros((21, 3), dtype=np.float32)
    body = np.zeros((33, 3), dtype=np.float32)

    if hand_results.multi_hand_landmarks:

        for hand_landmarks, handedness in zip(
            hand_results.multi_hand_landmarks,
            hand_results.multi_handedness
        ):

            label = handedness.classification[0].label

            landmark_list = []

            for landmark in hand_landmarks.landmark:
                landmark_list.append([
                    landmark.x,
                    landmark.y,
                    landmark.z
                ])

            landmark_array = np.array(
                landmark_list,
                dtype=np.float32
            )

            if label == "Left":
                left_hand = landmark_array
            else:
                right_hand = landmark_array

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    if pose_results.pose_landmarks:

        body_list = []

        for landmark in pose_results.pose_landmarks.landmark:
            body_list.append([
                landmark.x,
                landmark.y,
                landmark.z
            ])

        body = np.array(body_list, dtype=np.float32)

        mp_draw.draw_landmarks(
            img,
            pose_results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    combined = np.concatenate(
        (left_hand, right_hand, body),
        axis=0
    )

    # Capture one frame at a time
    if capturing and frame_count < 30:

        sequence.append(combined.copy())
        frame_count += 1

    if capturing and frame_count == 30:

        sequence_array = np.array(sequence)

        np.save("test_sequence.npy", sequence_array)

        print("\nSequence captured!")
        print("Shape:", sequence_array.shape)
        print("Total values:", sequence_array.size)

        capturing = False
        sequence = []
        frame_count = 0

    # Show capture progress
    cv2.putText(
        img,
        f"Frames: {frame_count}/30",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("ISL Bridge - Sequence Capture", img)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') and not capturing:
        sequence = []
        frame_count = 0
        capturing = True
        print("Capturing 30 frames...")

    if key == ord('q'):
        break

cap.release()
hands.close()
pose.close()
cv2.destroyAllWindows()
