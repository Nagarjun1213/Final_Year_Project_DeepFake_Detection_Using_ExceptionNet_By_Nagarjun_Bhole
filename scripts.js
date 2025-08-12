// Get elements
const fileInput = document.getElementById('fileInput');
const imagePreview = document.getElementById('imagePreview');
const videoPreview = document.getElementById('videoPreview');
const predictBtn = document.getElementById('predictBtn');
const result = document.getElementById('result');
const confidenceText = document.getElementById('confidenceText');
const imageCheckBtn = document.getElementById('imageCheckBtn');
const videoCheckBtn = document.getElementById('videoCheckBtn');
const realTimeCheckBtn = document.getElementById('realTimeCheckBtn');
const cameraSection = document.getElementById('cameraSection');
const cameraFeed = document.getElementById('cameraFeed');
const stopCameraBtn = document.getElementById('stopCameraBtn');

let stream = null;

// Show preview of uploaded image/video
fileInput.addEventListener('change', function (event) {
    const file = event.target.files[0];

    if (file) {
        const reader = new FileReader();

        // Display Image Preview
        if (file.type.startsWith('image/')) {
            reader.onload = function (e) {
                imagePreview.src = e.target.result;
                imagePreview.classList.remove('hidden');
                videoPreview.classList.add('hidden');
            };
            reader.readAsDataURL(file);
        }
        // Display Video Preview
        else if (file.type.startsWith('video/')) {
            const url = URL.createObjectURL(file);
            videoPreview.src = url;
            videoPreview.classList.remove('hidden');
            imagePreview.classList.add('hidden');
        }
    }
});

// Fake Prediction Button (Simulated)
predictBtn.addEventListener('click', function () {
    result.textContent = "Analyzing... Please wait.";
    confidenceText.textContent = "";
    result.className = 'result'; // Reset classes

    setTimeout(function () {
        const isFake = Math.random() > 0.5; // Random prediction for demo
        const confidence = (Math.random() * 50 + 50).toFixed(2); // Confidence between 50-100%

        // Set result message and class
        if (isFake) {
            result.textContent = "This is a DeepFake!";
            result.classList.add('result-fake');
        } else {
            result.textContent = "This is a real image/video.";
            result.classList.add('result-real');
        }

        // Show confidence
        confidenceText.textContent = `Confidence: ${confidence}%`;
        confidenceText.classList.add('confidence');

    }, 2000); // Simulating a delay
});

// Image Check Button Click
imageCheckBtn.addEventListener('click', function () {
    fileInput.accept = 'image/*';
    fileInput.click();
});

// Video Check Button Click
videoCheckBtn.addEventListener('click', function () {
    fileInput.accept = 'video/*';
    fileInput.click();
});

// Real-Time Camera Check Button Click
realTimeCheckBtn.addEventListener('click', function () {
    cameraSection.classList.remove('hidden');

    // Access Camera
    navigator.mediaDevices.getUserMedia({ video: true })
        .then(function (videoStream) {
            stream = videoStream;
            cameraFeed.srcObject = stream;
            cameraFeed.play();
        })
        .catch(function (err) {
            console.error("Error accessing the camera: ", err);
            alert("Unable to access the camera.");
        });
});

// Stop Camera Button Click
stopCameraBtn.addEventListener('click', function () {
    if (stream) {
        let tracks = stream.getTracks();
        tracks.forEach(track => track.stop());
        cameraFeed.srcObject = null;
        cameraSection.classList.add('hidden');
    }
});
