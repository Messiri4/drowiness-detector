import cv2
import mediapipe as mp
import os


BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


def initialize_face_mesh():
    model_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "models",
        "face_landmarker.task"
    )
    print("Model path:", model_path)
    print("Model exists:", os.path.exists(model_path))

    options = FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=model_path),
        running_mode=VisionRunningMode.IMAGE,
        num_faces=1,
        min_face_detection_confidence=0.5,
        min_face_presence_confidence=0.5,
        min_tracking_confidence=0.5
    )

    return FaceLandmarker.create_from_options(options)


def detect_face_landmarks(frame, face_landmarker):
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=frame_rgb
    )

    result = face_landmarker.detect(mp_image)

    return result, frame_rgb


def draw_landmarks(frame, face_landmarks):
    height, width, _ = frame.shape

    # Draw individual landmark points for now.
    for face in face_landmarks:
        for landmark in face:
            x = int(landmark.x * width)
            y = int(landmark.y * height)

            cv2.circle(
                frame,
                (x, y),
                1,
                (0, 255, 0),
                -1
            )