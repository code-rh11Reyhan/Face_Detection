import cv2
import mediapipe as mp

img = cv2.imread('./images/female.png')

if img is None:
    print("Image not found")
    exit()

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

with mp_face_detection.FaceDetection(
        min_detection_confidence=0.5,
        model_selection=0) as face_detection:

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = face_detection.process(rgb_img)

    annotated_image = img.copy()
    

    if not results.detections:
        cv2.putText(
            annotated_image,
            "No Face Detected",
            (50, 50),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0, 0, 255),
            2
        )
    
    else:
        for detection in results.detections:
            # mp_drawing.draw_detection(annotated_image, detection)
            h, w , _ = annotated_image.shape
            bbox = detection.location_data.relative_bounding_box
            x = int(bbox.xmin*w)
            y = int(bbox.ymin*h)
            box_width = int(bbox.width*w)
            box_height = int(bbox.height*h)

            face= annotated_image[y:y+box_height, x:x+box_width]
            
            blurred_face = cv2.blur(face, (20, 20))

            annotated_image[y:y+box_height, x:x+box_width] = blurred_face


    cv2.imshow("Face Detection", annotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()