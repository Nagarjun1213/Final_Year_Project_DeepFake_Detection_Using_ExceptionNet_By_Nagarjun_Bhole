from flask import Flask, render_template, request, redirect, url_for, jsonify
from werkzeug.utils import secure_filename
import tensorflow as tf
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image
import cv2
import os

# Initialize Flask app
app = Flask(__name__)

# Load trained models
IMAGE_MODEL_PATH = r'C:\Users\hp\Desktop\ENGG\BEIT\BE PROJECT\xception_deepfake_model.h5'
VIDEO_MODEL_PATH = r'C:\Users\hp\Desktop\ENGG\BEIT\BE PROJECT\deepfake_detection_model2.h5'

image_model = load_model(IMAGE_MODEL_PATH)
video_model = load_model(VIDEO_MODEL_PATH)

# Define allowed extensions and upload folder
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'avi'}
UPLOAD_FOLDER = r'C:\Users\hp\Desktop\ENGG\BEIT\BE PROJECT\static\uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Function to check allowed file extensions
def allowed_file(filename, file_type):
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in (ALLOWED_IMAGE_EXTENSIONS if file_type == "image" else ALLOWED_VIDEO_EXTENSIONS)

# Prediction function for images (with confidence)
def predict_image(image_path):
    img = Image.open(image_path)
    img = img.resize((299, 299))  # Xception input size
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = image_model.predict(img)
    confidence = float(prediction[0][0])
    label = "Fake" if confidence < 0.5 else "Real"
    confidence_percent = confidence * 100 if label == "Real" else (1 - confidence) * 100

    return label, round(confidence_percent, 2)

# Function to extract frames from a video
def extract_frames(video_path, target_size=(224, 224)):
    cap = cv2.VideoCapture(video_path)
    frames = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, target_size)
        frame = frame / 255.0
        frames.append(frame)

    cap.release()
    return np.array(frames)

# Prediction function for videos (with confidence)
def predict_video(video_path):
    frames = extract_frames(video_path)

    if len(frames) == 0:
        return "Error", 0.0

    frames = np.array(frames)
    if frames.ndim == 3:
        frames = np.expand_dims(frames, axis=0)

    predictions = video_model.predict(frames)
    avg_prediction = np.mean(predictions)
    label = "Fake" if avg_prediction < 0.5 else "Real"
    confidence_percent = avg_prediction * 100 if label == "Real" else (1 - avg_prediction) * 100

    return label, round(confidence_percent, 2)

# Home route
@app.route('/')
def index():
    return render_template('index.html')

# Upload and predict route
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect(request.url)

    file = request.files['file']

    if file.filename == "":
        return jsonify({"error": "No selected file"})

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    file_ext = filename.rsplit('.', 1)[1].lower()

    if file_ext in ALLOWED_IMAGE_EXTENSIONS:
        label, confidence = predict_image(file_path)
    elif file_ext in ALLOWED_VIDEO_EXTENSIONS:
        label, confidence = predict_video(file_path)
    else:
        label, confidence = "Unsupported file format", 0.0

    return render_template('index.html', result=label, confidence=confidence, filename=filename)

# Real-time Camera Prediction Route
@app.route('/predict_camera', methods=['POST'])
def predict_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return jsonify({'error': 'Unable to access camera'})

    ret, frame = cap.read() 
    cap.release()

    if not ret:
        return jsonify({'error': 'Failed to capture image'})

    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    img_path = os.path.join(app.config['UPLOAD_FOLDER'], 'captured_frame.jpg')
    img.save(img_path)

    label, confidence = predict_image(img_path)

    return jsonify({'result': label, 'confidence': confidence, 'image_path': img_path})

if __name__ == "__main__":
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    app.run(debug=True)
