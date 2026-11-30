# VintPixAI: image deblurring web app

Bachelor's thesis project (National Polytechnic University of Armenia, 2024): a web front end and a Flask API that deblurs an image with a TensorFlow model.

## Structure

- `backend/server.py`: Flask API. `POST /deblur` takes `{"image": "<base64>"}` and returns `{"deblurred_image": "<base64 JPEG>"}`.
- `backend/deblur_model.h5`: trained Keras model.
- `frontend/`: HTML, CSS and AngularJS pages.

## Model

A small convolutional encoder-decoder: one convolution layer (32 filters) and one transposed convolution layer (3 channels), each with batch normalisation. Input images are resized to 500 x 500. It is a baseline model, and no benchmark scores are published here.

## Run the API

```bash
cd backend
pip install -r requirements.txt
python server.py
```

The server listens on port 5000 unless the `PORT` environment variable is set.

Thesis documents are in [Hybrid-Image-Restoration](https://github.com/andyyounes/Hybrid-Image-Restoration).
