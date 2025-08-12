🎭 DeepFake Detection using XceptionNet


📌 Overview
Deepfake technology has revolutionized digital media manipulation, enabling hyper-realistic fake videos and images by altering facial expressions, voice, and motion. While beneficial for creative applications, deepfakes are increasingly exploited for:

Identity theft

Fake news and disinformation campaigns

Non-consensual content creation

This project presents a DeepFake Detection System leveraging the XceptionNet CNN architecture for image and video analysis. The system identifies subtle artifacts introduced during deepfake creation, ensuring 95% detection accuracy across diverse datasets.

🛠️ Key Features
Image & Video Support – Detects fakes in both formats.

High Accuracy – 95% average detection accuracy.

Fast Processing – < 2s for images, < 10s for videos.

Confidence Score – Outputs probability of media being fake.

User-Friendly Web Interface – Simple upload & result display.

Report Generation – Export analysis reports for documentation.

🎯 Objectives
Automate DeepFake Detection – Reduce reliance on manual forensic analysis.

Enhance Digital Security – Prevent misinformation and fraud.

Achieve High Precision – Minimize false positives & false negatives.

Scalable Deployment – Support social media, forensic labs, and law enforcement.


Technical Stack
Languages & Libraries

Python 3.8+

TensorFlow / Keras

OpenCV

NumPy, Pandas

Flask (for GUI)

Tools

Google Colab – Model training

Overleaf – Documentation

Draw.io – Architecture diagrams

📂 System Workflow
Video/Image Input – User uploads media for verification.

Frame Extraction (for videos) – Converts videos into individual frames.

Preprocessing – Resizes, normalizes, and optionally crops faces.

Feature Extraction (XceptionNet) – Detects deepfake artifacts.

Confidence Aggregation – Combines frame-level scores into a final probability.

Classification – Outputs “Real” or “Fake” with confidence score.

⚙️ Requirements
Hardware
Intel Core i7 or higher

NVIDIA CUDA-enabled GPU (e.g., RTX 3080 or better)

16 GB RAM or higher

500 GB SSD storage

Software
OS: Windows 10 / Ubuntu 20.04

Python 3.8+

TensorFlow, Keras, OpenCV, NumPy, Pandas

IDE: VS Code / PyCharm

(Optional) Google Colab for training

🖼️ GUI Features
Media Upload Section – Upload images or videos.

Results Display – Shows classification and confidence score.

Processing Status – Real-time analysis progress.

Report Generation – Download detailed detection reports.

📊 Experimental Results
Metric	Value
Accuracy	95%
Precision	92%
Recall	94%
F1-Score	93%












