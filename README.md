**Computer Vision — Real-time Face Detection**

A small, focused demo that uses OpenCV's Haar Cascade classifier to perform real-time human face detection from a webcam. The project is intentionally minimal and great as a learning reference or starting point for more advanced computer vision experiments.

**Features**
- **Real-time detection:** Uses the system webcam to detect faces live.
- **Haar cascade:** Built on OpenCV's `haarcascade_frontalface_default.xml` for lightweight detection.
- **Easy to extend:** Swap classifiers, change camera source, or add tracking/recording logic.

**Prerequisites**
- Python 3.8+ (3.10/3.11/3.12/3.13 tested)
- A working webcam or a video capture device

**Installation**
1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install the minimal dependency:
   ```bash
   pip install opencv-python
   ```

**Run the app**
1. Start the program:
   ```bash
   python app.py
   ```
2. A window titled "Camera - Object Detection" will appear. Press `q` to quit.

**Quick Configuration**
- Change the camera index if your system uses a different device: edit `cv2.VideoCapture(0)` in [app.py](app.py).
- Adjust resolution using `cap.set(cv2.CAP_PROP_FRAME_WIDTH, ...)` and `cv2.CAP_PROP_FRAME_HEIGHT` in [app.py](app.py).
- Swap or tune the cascade: the code uses OpenCV's bundled `haarcascade_frontalface_default.xml`. To try other detectors, change `cascade_path` in [app.py](app.py).

**How it works (brief)**
- The script captures frames from the webcam, converts them to grayscale, and runs `detectMultiScale` on the configured Haar cascade.
- Detected faces are drawn as green rectangles with a small label and printed to the console.

**Troubleshooting**
- If the camera fails to open, confirm no other app is using the webcam and try a different index (1, 2).
- If detections are poor, try different lighting, reduce detection `scaleFactor`/`minNeighbors`, or use a more modern detector (e.g., DNN-based models).
- On headless servers (no GUI) use a saved video file or adapt the script to write frames to disk instead of `cv2.imshow`.

**Contributing**
- Open an issue to discuss a change, or submit a pull request with improvements (e.g., add argument parsing, tests, or additional detection models).

**License & Contact**
- MIT License by project owner.
- Questions or collaboration: open an issue or contact the repository owner.

Enjoy exploring computer vision — happy hacking!
"# computer-virsion1" 
