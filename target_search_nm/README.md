Classroom Object Detection Using YOLOv4-Tiny

1. Project Overview

This project implements an image-based object detection system using YOLOv4-Tiny, OpenCV and Python.

The primary objective is to identify and locate objects present inside a classroom environment using a pre-trained deep learning model.

The system processes a classroom image, detects objects recognised by the YOLO model, and displays their names along with confidence scores. Bounding boxes are drawn around the detected objects to indicate their locations.

This project serves as an initial implementation of the target detection module for an indoor drone-based object search system.

2. Objectives

- Implement object detection using YOLOv4-Tiny.
- Load and process classroom images using OpenCV.
- Identify objects present in the environment.
- Display detected objects with bounding boxes.
- Calculate and display detection confidence scores.
- Save the final detection results for further analysis.
- Establish a foundation for integrating object detection with an indoor drone navigation system.

3. Technologies Used

Technology| Purpose
Python| Programming language
OpenCV| Image processing and object detection
NumPy| Numerical operations and array processing
YOLOv4-Tiny| Pre-trained object detection model
COCO Dataset| Object classification dataset
Ubuntu 24.04.5 LTS| Development environment

4. Project Structure

The project directory is organised as follows:

Classroom_Object_Detection/
│
├── images/
│   └── classroom.png
│
├── models/
│   ├── yolov4-tiny.cfg
│   ├── yolov4-tiny.weights
│   └── coco.names
│
├── screenshots/
│   └── detection_result.png
│
├── object_detection.py
│
└── README.md

Folder Description

images/

- Contains the input classroom image used for object detection.

models/

- "yolov4-tiny.cfg": Configuration file defining the YOLOv4-Tiny network architecture.
- "yolov4-tiny.weights": Pre-trained model weights.
- "coco.names": Contains the names of the object classes supported by the COCO dataset.

screenshots/

- Stores the output image generated after object detection.

object_detection.py

- Main Python program responsible for loading the model, processing the image, detecting objects and generating the output.

5. Installation Requirements

The project was developed using Python on Ubuntu.

Step 1: Install Python

Check whether Python is installed:

python3 --version

Step 2: Install Required Libraries

Install OpenCV and NumPy:

pip install opencv-python numpy

Step 3: Download YOLOv4-Tiny Files

The following files are required:

- YOLOv4-Tiny configuration file.
- YOLOv4-Tiny pre-trained weights.
- COCO class names file.

Place all three files inside the "models/" directory.

The model files can be obtained from the official Darknet repository and its associated model resources.

6. Execution

Step 1: Navigate to the Project Directory

Open the Ubuntu terminal and navigate to the project folder:

cd ~/Classroom_Object_Detection

Step 2: Run the Python Program

Execute:

python3 object_detection.py

Step 3: Object Detection

Once executed, the program:

1. Loads the classroom image.
2. Loads the YOLOv4-Tiny configuration and weights.
3. Prepares the image for processing.
4. Performs object detection.
5. Calculates confidence scores.
6. Removes duplicate detections using Non-Maximum Suppression (NMS).
7. Draws bounding boxes around detected objects.
8. Saves the resulting image inside the "screenshots/" directory.

The detection result is also displayed in an OpenCV window.

Press any key to close the output window.

7. Detection Parameters

The following parameters are used in the implementation:

Parameter| Value| Description
Input image size| 416 × 416| Image size used by the YOLO network
Confidence threshold| 0.10| Minimum detection confidence
NMS threshold| 0.40| Used to eliminate overlapping detections
Model| YOLOv4-Tiny| Lightweight object detection model

The confidence score is calculated using:

confidence = objectness * class_score

Only detections exceeding the specified confidence threshold are considered.

8. Debugging and Verification

Additional debugging statements have been included to monitor the detection process.

These statements display:

- Original image dimensions.
- Input blob dimensions.
- Minimum and maximum pixel values.
- Presence of NaN and Inf values.
- Number of YOLO output layers.
- Maximum objectness score.
- Maximum class score.
- Maximum calculated confidence.
- Number of detections before Non-Maximum Suppression.

These checks help identify potential problems during model loading and image processing.

9. Expected Output

The program generates an output image containing:

- Green bounding boxes around detected objects.
- Object labels.
- Confidence scores associated with each detection.

The processed image is saved as:

screenshots/detection_result.png

10. Limitations

- The current implementation processes a static image rather than a live camera feed.
- The model is pre-trained on the COCO dataset.
- Objects not included in the COCO dataset may not be recognised.
- Small or partially hidden objects may be difficult to detect.
- The current implementation does not perform drone navigation or autonomous movement.

In particular, classroom-specific objects such as blackboards may require a custom-trained detection model.

11. Future Improvements

The project can be extended by:

- Integrating live camera input.
- Connecting the detection module to a drone camera.
- Training a custom YOLO model to recognise classroom-specific objects.
- Improving detection accuracy.
- Integrating the detection module with ROS 2.
- Implementing target localisation and search within an indoor environment.
- Connecting object detection results with the drone navigation system.

12. Project Context

This implementation is an initial step towards developing an indoor drone-based target search system.

The long-term objective is to enable a drone to search an indoor environment, recognise specified objects and support autonomous target identification.

The current implementation focuses on establishing the object detection functionality before integrating it with the drone's camera and navigation modules.

---

Project Status: Initial object detection implementation completed.

Development Environment: Ubuntu 24.04.5 LTS

Primary Framework: OpenCV DNN with YOLOv4-Tiny
