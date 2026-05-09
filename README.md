# Gesture-Based Virtual Mouse

## Project Overview

The Gesture-Based Virtual Mouse is a computer vision based project that enables users to control computer mouse operations using hand gestures instead of a physical mouse. The system uses a webcam to capture live hand movements and performs operations such as cursor movement, left click, right click, and scrolling in real time.

This project is developed using Python along with OpenCV, MediaPipe, and PyAutoGUI libraries. MediaPipe is used for accurate hand landmark detection, OpenCV is used for video capturing and image processing, and PyAutoGUI is used to perform mouse actions on the computer system.

The project demonstrates the practical implementation of Artificial Intelligence and Computer Vision in Human Computer Interaction systems.

---

## Features

- Real-time hand tracking using webcam
- Cursor movement using index finger
- Left click using hand gesture
- Right click using hand gesture
- Scroll up and scroll down functionality
- Smooth cursor control
- Touchless computer interaction system

---

## Technologies Used

### Programming Language
- Python

### Libraries and Tools
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## Working Principle

The webcam captures live video frames continuously. These frames are processed using OpenCV and passed to MediaPipe Hands for hand landmark detection. MediaPipe identifies important hand points such as fingertips and finger joints.

The system analyzes the positions of the fingers and detects predefined gestures. Based on these gestures, corresponding mouse actions are performed.

- Index finger movement controls the cursor.
- Thumb and index finger gesture performs left click.
- Index and middle finger gesture performs right click.
- Specific gestures are used for scrolling operations.

PyAutoGUI converts these detected gestures into actual mouse operations on the computer.

---

## Applications

- Touchless computer control systems
- Smart presentation systems
- Human Computer Interaction projects
- Artificial Intelligence learning projects
- Computer Vision applications
- Assistive technology systems

---

## Advantages

- Eliminates dependency on physical mouse devices
- Provides touch-free interaction
- Demonstrates real-time AI implementation
- Low-cost and easy-to-develop system
- Useful for learning computer vision concepts
- Beginner-friendly project for AI and OpenCV

---

## Limitations

- Accuracy depends on lighting conditions
- Webcam quality affects performance
- Slight delay may occur during processing
- Fast hand movements may reduce tracking accuracy

---

## Future Enhancements

- Drag and drop functionality
- Volume control using gestures
- Zoom in and zoom out gestures
- Multi-hand gesture support
- Custom gesture configuration
- Improved accuracy using advanced filtering algorithms

---

## Installation and Execution

### Step 1: Install Required Libraries

```bash
pip install opencv-python mediapipe pyautogui numpy
