from flask import Blueprint, render_template, request
import tensorflow as tf
import numpy as np
import os
import io
import base64
from PIL import Image

# Blueprint for prediction routes
predict_app = Blueprint('predict_app', __name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the trained model
model = tf.keras.models.load_model(os.path.join(BASE_DIR, "best_model.h5"))

# Class labels
class_names = ['Glioma', 'Meningioma', 'No Tumor', 'Pituitary']

def preprocess_image(img_bytes):
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    img = img.resize((128, 128))
    img_array = np.asarray(img, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

@predict_app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    image_path = None

    if request.method == "POST":
        file = request.files.get("file")
        if file and file.filename:
            img_bytes = file.read()

            # Preprocess and predict in memory (no disk write needed for serverless hosts)
            img_array = preprocess_image(img_bytes)
            preds = model.predict(img_array)
            class_index = np.argmax(preds, axis=1)[0]
            prediction = class_names[class_index]

            # Encode uploaded image as a base64 data URI for display
            mime_type = file.mimetype or "image/png"
            encoded = base64.b64encode(img_bytes).decode("utf-8")
            image_path = f"data:{mime_type};base64,{encoded}"

    return render_template("index.html", prediction=prediction, image_path=image_path)
