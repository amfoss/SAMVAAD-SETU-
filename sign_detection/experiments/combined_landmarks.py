import cv2
import mediapipe as mp
import numpy as np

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

while True:

    success, img = cap.read()

    if not success:
        print("Cannot access webcam")
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    hand_results = hands.process(img_rgb)
    pose_results = pose.process(img_rgb)

    # Reserve space for both hands
    left_hand = np.zeros((21, 3), dtype=np.float32)
    right_hand = np.zeros((21, 3), dtype=np.float32)

    # Reserve space for body
    body = np.zeros((33, 3), dtype=np.float32)

    # Track which hands are detected
    left_detected = False
    right_detected = False

    # Extract hand landmarks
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
                left_detected = True
            else:
                right_hand = landmark_array
                right_detected = True

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # Extract body landmarks
    if pose_results.pose_landmarks:

        landmark_list = []

        for landmark in pose_results.pose_landmarks.landmark:
            landmark_list.append([
                landmark.x,
                landmark.y,
                landmark.z
            ])

        body = np.array(landmark_list, dtype=np.float32)

        mp_draw.draw_landmarks(
            img,
            pose_results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    # Combine all landmarks
    combined = np.concatenate(
        (left_hand, right_hand, body),
        axis=0
    )

    # Display webcam
    cv2.imshow("ISL Bridge - Combined Landmarks", img)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):

        print("\nCombined Shape:", combined.shape)
        print("Total Values:", combined.size)

        print("Left Hand Detected:", left_detected)
        print("Right Hand Detected:", right_detected)
        print("Body Detected:", pose_results.pose_landmarks is not None)

        print("\nCombined Array:")
        print(combined)

    if key == ord('q'):
        break

cap.release()
hands.close()
pose.close()
cv2.destroyAllWindows()