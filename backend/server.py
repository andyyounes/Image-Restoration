
from flask import Flask, request, jsonify
import base64
import cv2
import numpy as np
import tensorflow as tf
from PIL import Image
from tensorflow.keras.models import load_model
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
# Load the pre-trained deblurring model
model = load_model('./deblur_model.h5')

# Function to preprocess the image for deblurring
def preprocess_image(base64_image, target_size=(500, 500)):
    # Decode base64 image
    image_data = base64.b64decode(base64_image)
    nparr = np.frombuffer(image_data, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Convert to RGB
    #img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize image while maintaining aspect ratio
    img = cv2.resize(img, target_size)
    
    # Normalize image
    img = img / 255.0

    return img

# API endpoint for deblurring images
@app.route('/deblur', methods=['POST'])
def deblur_image():
    try:
        # Get base64 encoded image from request data
        data = request.get_json()
        base64_image = data['image']
        
        # Preprocess the image
        img = preprocess_image(base64_image)
        
        # Deblur the image using the pre-trained model
        deblurred_img = model.predict(np.expand_dims(img, axis=0))
        deblurred_img = np.squeeze(deblurred_img, axis=0)
        deblurred_img = np.clip(deblurred_img * 255, 0, 255).astype(np.uint8)
        
        # Encode the deblurred image to base64
        _, img_encoded = cv2.imencode('.jpg', deblurred_img)
        base64_deblurred_img = base64.b64encode(img_encoded).decode('utf-8')

        return jsonify({'deblurred_image': base64_deblurred_img})
    except Exception as e:
        print(e)
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))  # default to 5000 locally
    app.run(host="0.0.0.0", port=port, debug=False)
