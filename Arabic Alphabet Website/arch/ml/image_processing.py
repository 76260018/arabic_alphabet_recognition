import io
import numpy as np
from PIL import Image, UnidentifiedImageError

MAX_FILE_SIZE = 2 * 1024 * 1024

class InvalidImageError(Exception):
    pass

def open_image(image_bytes: bytes):
    if len(image_bytes) > MAX_FILE_SIZE:
        raise InvalidImageError("The image must be 2 MB or smaller")

    try: 
        image = Image.open(io.BytesIO(image_bytes))
        image.load()

    except (UnidentifiedImageError, OSError):
        raise InvalidImageError("The file is not a valid image")

    if image.format not in ("PNG", "JPEG"):
        raise InvalidImageError("Only PNG and JPEG images are allowed")

    return image


def prepare_image(image_bytes: bytes):
    image = open_image(image_bytes)
    image = image.convert("L")
    image = image.resize((32, 32))
    pixels = np.array(image, dtype=np.float32)
    return pixels.T.reshape(1, 1024)