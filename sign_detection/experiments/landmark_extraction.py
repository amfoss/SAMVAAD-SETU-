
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

    hand_arrays = []
    pose_array = None

    # ---------------- HAND LANDMARKS ----------------

    if hand_results.multi_hand_landmarks:

        for hand_landmarks in hand_results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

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

            hand_arrays.append(landmark_array)

    # ---------------- BODY LANDMARKS ----------------

    if pose_results.pose_landmarks:

        mp_draw.draw_landmarks(
            img,
            pose_results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        pose_list = []

        for landmark in pose_results.pose_landmarks.landmark:

            pose_list.append([
                landmark.x,
                landmark.y,
                landmark.z
            ])

        pose_array = np.array(
            pose_list,
            dtype=np.float32
        )

    cv2.imshow("ISL Bridge - Hand + Body Extraction", img)

    key = cv2.waitKey(1) & 0xFF

    # Press S to print landmarks
    if key == ord('s'):

        print("\n========== HAND LANDMARKS ==========")

        if hand_arrays:
            for i, array in enumerate(hand_arrays):
                print(f"\nHand {i + 1}:")
                print(array)
                print("Shape:", array.shape)
                print("Total values:", array.size)
        else:
            print("No hands detected!")

        print("\n========== BODY LANDMARKS ==========")

        if pose_array is not None:
            print(pose_array)
            print("Shape:", pose_array.shape)
            print("Total values:", pose_array.size)
        else:
            print("No body detected!")

    # Press Q to quit
    if key == ord('q'):
        break

cap.release()
hands.close()
pose.close()
cv2.destroyAllWindows()
