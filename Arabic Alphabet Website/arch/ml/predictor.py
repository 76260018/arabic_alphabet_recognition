from pathlib import Path
import tensorflow as tf
import numpy as np
from arch.ml.image_processing import prepare_image


MODEL_PATH = Path(__file__).resolve().parents[2]/"model"/"arabic_model.keras"

model = tf.keras.models.load_model(MODEL_PATH)


LETTERS = ['أ', 'ب', 'ت', 'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز', 'س', 'ش', 'ص',
           'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ك', 'ل', 'م', 'ن', 'ه', 'و', 'ي']

def predict_letter(image_bytes: bytes):
    model_input = prepare_image(image_bytes)
    scores = model.predict(model_input, verbose=0)[0]
    probabilities = tf.nn.softmax(scores).numpy()
    index = int(np.argmax(probabilities))
    return LETTERS[index], float(probabilities[index]) * 100