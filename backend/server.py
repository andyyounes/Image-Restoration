from flask import Flask, request, jsonify
import base64
import cv2
import numpy as np
import tensorflow as tf
from PIL import Image
from tensorflow.keras.models import load_model
from flask_cors import CORS
import os

app = Flask(__name__)
# Allow all origins (for now). Later, restrict to your Vercel frontend domain.
CORS(app, resources={r"/*": {"origins": "*"}})

# Health check route
@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

# Load the pre-trained deblurring model
model = load_model('./deblur_model.h5')

def preprocess_image(base64_image, target_size=(500, 500)):
    image_data = base64.b64decode(base64_image)
    nparr = np.frombuffer(image_data, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    img = cv2.resize(img, target_size)
    img = img / 255.0
    return img

@app.route('/deblur', methods=['POST'])
def deblur_image():
    try:
        data = request.get_json()
        base64_image = data['image']
        img = preprocess_image(base64_image)
        deblurred_img = model.predict(np.expand_dims(img, axis=0))
        deblurred_img = np.squeeze(deblurred_img, axis=0)
        deblurred_img = np.clip(deblurred_img * 255, 0, 255).astype(np.uint8)
        _, img_encoded = cv2.imencode('.jpg', deblurred_img)
        base64_deblurred_img = base64.b64encode(img_encoded).decode('utf-8')
        return jsonify({'deblurred_image': base64_deblurred_img})
    except Exception as e:
        print(e)
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
