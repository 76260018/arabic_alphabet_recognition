from arch.ml.image_processing import open_image
from arch.ml.predictor import predict_letter
from arch.repositories.recognition_repository import add_recognition
from arch.repositories.recognition_repository import add_recognition, get_recognitions, delete_recognition

CONTENT_TYPES = {"PNG": "image/png", "JPEG": "image/jpeg"}


def recognize_and_save(student_id: int, image_bytes: bytes):
    image = open_image(image_bytes)
    content_type = CONTENT_TYPES[image.format]

    letter, confidence = predict_letter(image_bytes)

    add_recognition(student_id, image_bytes, content_type, letter, confidence)
    return letter, confidence

def get_history(student_id: int):
    return get_recognitions(student_id)

def delete_history_item(student_id: int, recognition_id: int):
    return delete_recognition(student_id, recognition_id)

