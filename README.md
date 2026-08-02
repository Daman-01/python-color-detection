# Python Color Detection and Virtual Paint

A real-time computer vision application that detects a blue-colored object through a webcam and uses its movement to draw on a virtual canvas.

## Features

- Real-time webcam input
- Blue color detection using the HSV color space
- Object tracking using contours
- Virtual drawing canvas
- Smooth drawing using previous object coordinates
- Live camera preview
- Color mask preview
- Clear canvas functionality

## Technologies Used

- Python
- OpenCV
- NumPy

## How It Works

1. The application captures live video from the webcam.
2. Each camera frame is converted from BGR to HSV color space.
3. A blue color range is used to create a mask.
4. Contours are detected from the color mask.
5. The largest valid contour is selected.
6. The center of the detected object is calculated.
7. The movement of the object is used to draw on a virtual canvas.
8. The canvas is combined with the live camera frame.

## Controls

- Press `C` to clear the drawing canvas.
- Press `Esc` to close the application.

## Installation

Clone the repository:

`bash
git clone https://github.com/Daman-01/python-color-detection.git


## Installation and Usage

Move into the project folder:


``bash
cd python-color-detection:


Install the required libraries:
pip install opencv -python numpy:


Run the application:
python paint.py:


Learning Outcomes
Python programming
Computer vision fundamentals
OpenCV image processing
HSV color detection
Contour detection
Real-time object tracking
Webcam integration
NumPy array operations:


Author
Daman Kumar
