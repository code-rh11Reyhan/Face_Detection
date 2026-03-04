import cv2
import mediapipe as mp

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

with mp_face_detection.FaceDetection(
        model_selection=0,
        min_detection_confidence=0.5) as face_detection:

    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        # Convert properly to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_rgb.flags.writeable = False
        results = face_detection.process(frame_rgb)

        frame_rgb.flags.writeable = True

        if results.detections:
            h, w, _ = frame.shape

            for detection in results.detections:
                bbox = detection.location_data.relative_bounding_box

                x = int(bbox.xmin * w)
                y = int(bbox.ymin * h)
                box_width = int(bbox.width * w)
                box_height = int(bbox.height * h)

                # Clamp coordinates safely
                x1 = max(0, x)
                y1 = max(0, y)
                x2 = min(w, x + box_width)
                y2 = min(h, y + box_height)

                face = frame[y1:y2, x1:x2]

                # Prevent empty slice crash
                if face.size != 0:
                    blurred_face = cv2.blur(face, (35, 35))
                    frame[y1:y2, x1:x2] = blurred_face

        cv2.imshow('Mediapipe Face Detection', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()