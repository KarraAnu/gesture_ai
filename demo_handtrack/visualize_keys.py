import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import pdb



from mediapipe_util.get_landmarks import base_mark_image
from image_read.landmark_interpret import get_binary




cap = cv2.VideoCapture(0)
test = 1

base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(base_options=base_options,num_hands=2)
detector = vision.HandLandmarker.create_from_options(options)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    # Capture frame-by-frame
    ret, image = cap.read()
    image = cv2.flip(image, 1) 
    if not ret:
        print("Error: Failed to grab frame.")
        break

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    detection_result = detector.detect(mp_image)
    annotated_image = base_mark_image(image, detection_result)

    left, right = get_binary(detection_result)
    
    if len(detection_result.handedness) > 0:
        cv2.putText(image, left + " " + right,(10, 30), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 255, 0), 2)


    cv2.imshow("iejrbgwieljbrg", annotated_image)
    # if detection_result.hand_landmarks:
    #     pdb.set_trace()
        
    # # if detection_result.hand_landmarks:
    # #     cv2.putText(image, f"HAND ({len(detection_result.hand_landmarks)})",
    # #                 (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    # # else:
    # #     cv2.putText(image, "no hand", (10, 30),
    # #                 cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # # Display the resulting frame
    # cv2.imshow('Webcam Feed', image)

    # Press 'q' on the keyboard to exit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the capture and close windows
cap.release()
cv2.destroyAllWindows()





