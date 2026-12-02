import mediapipe as mp
import cv2

HAND_CONNECTIONS = frozenset([
    # Thumb
    (0, 1), (1, 2), (2, 3), (3, 4),
    # Index
    (0, 5), (5, 6), (6, 7), (7, 8),
    # Middle
    (5, 9), (9, 10), (10, 11), (11, 12),
    # Ring
    (9, 13), (13, 14), (14, 15), (15, 16),
    # Pinky
    (13, 17), (17, 18), (18, 19), (19, 20),
    # Palm
    (0, 17),
])

# Named indices — if you want readable code instead of magic numbers
WRIST = 0
THUMB_TIP = 4
INDEX_FINGER_MCP, INDEX_FINGER_PIP, INDEX_FINGER_DIP, INDEX_FINGER_TIP = 5, 6, 7, 8
MIDDLE_FINGER_MCP, MIDDLE_FINGER_PIP, MIDDLE_FINGER_DIP, MIDDLE_FINGER_TIP = 9, 10, 11, 12
RING_FINGER_MCP, RING_FINGER_PIP, RING_FINGER_DIP, RING_FINGER_TIP = 13, 14, 15, 16
PINKY_MCP, PINKY_PIP, PINKY_DIP, PINKY_TIP = 17, 18, 19, 20


def base_mark_image(frame, detection):
    h, w = frame.shape[:2] 
    for hand in detection.hand_landmarks:
        for ind1, ind2 in HAND_CONNECTIONS:
            cv2.line(frame, (int(hand[ind1].x * w), int(hand[ind1].y * h)), (int(hand[ind2].x * w), int(hand[ind2].y * h)), (255, 255, 255), 2)

        for landmark in hand:
            x, y = int(landmark.x * w), int(landmark.y * h)
            cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

    return frame
            
            
