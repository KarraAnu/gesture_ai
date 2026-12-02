import mediapipe as mp
import cv2



INFLECTION_PAIRS = ((3,4), (6,8), (10,12), (14,16), (18,20))

def get_binary(detection):
    right = ""
    left = ""
    for ind1 in range(len(detection.hand_landmarks)):
        hand = detection.hand_landmarks[ind1]
        for lower, higher in INFLECTION_PAIRS[1:]:
            if detection.handedness[ind1][0].category_name == "Right":
                if hand[higher].y > hand[lower].y:
                     right = "1" + right
                else:
                    right = "0" + right
            if detection.handedness[ind1][0].category_name == "Left":
                if hand[higher].y > hand[lower].y:
                    left += "1"
                else:
                    left += "0"
        if detection.handedness[ind1][0].category_name == "Right":
            if hand[3].x > hand[4].x:
                right += "1"
            else:
                right += "0"
        if detection.handedness[ind1][0].category_name == "Left":
            if hand[3].x < hand[4].x:
                left = "1" + left
            else:
                left = "0" + left

    return right, left