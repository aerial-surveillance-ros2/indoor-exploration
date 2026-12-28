import cv2
import numpy as np
import os

--------------------------------

1. Define file paths

--------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(file))

IMAGE_PATH = os.path.join(
BASE_DIR, "images", "classroom.png"
)

CONFIG_PATH = os.path.join(
BASE_DIR, "models", "yolov4-tiny.cfg"
)

WEIGHTS_PATH = os.path.join(
BASE_DIR, "models", "yolov4-tiny.weights"
)

NAMES_PATH = os.path.join(
BASE_DIR, "models", "coco.names"
)

--------------------------------

2. Check whether files exist

--------------------------------

for path in [
IMAGE_PATH,
CONFIG_PATH,
WEIGHTS_PATH,
NAMES_PATH
]:
if not os.path.exists(path):
raise FileNotFoundError(
f"File not found: {path}"
)

--------------------------------

3. Load classroom image

--------------------------------

image = cv2.imread(IMAGE_PATH)

if image is None:
raise ValueError("Could not load classroom image!")

height, width = image.shape[:2]

print("Classroom image loaded successfully!")

--------------------------------

4. Load YOLO class names

--------------------------------

with open(NAMES_PATH, "r") as file:
classes = [
line.strip() for line in file.readlines()
]

--------------------------------

5. Load YOLOv4-Tiny model

--------------------------------

net = cv2.dnn.readNetFromDarknet(
CONFIG_PATH,
WEIGHTS_PATH
)

print("YOLOv4-Tiny model loaded successfully!")

--------------------------------

6. Get output layer names

--------------------------------

layer_names = net.getLayerNames()

output_layers = [
layer_names[i - 1]
for i in net.getUnconnectedOutLayers().flatten()
]

--------------------------------

7. Prepare image for detection

--------------------------------

blob = cv2.dnn.blobFromImage(
image,
scalefactor=1 / 255.0,
size=(416, 416),
swapRB=True,
crop=False
)

net.setInput(blob)

==========================================

DEBUG: Check image input

==========================================

print("\n========== INPUT DEBUG ==========")

print("Original image shape:", image.shape)
print("Blob shape:", blob.shape)

print("Blob minimum:", np.min(blob))
print("Blob maximum:", np.max(blob))

print("Contains NaN:", np.isnan(blob).any())
print("Contains Inf:", np.isinf(blob).any())

print("========== END INPUT DEBUG ==========\n")

--------------------------------

8. Perform object detection

--------------------------------

outputs = net.forward(output_layers)

==========================================

DEBUG: Inspect YOLO output

==========================================

print("\n========== YOLO DEBUG ==========")

print("Number of output layers:", len(outputs))

for i, output in enumerate(outputs):

print(f"\nOutput layer {i}")  
print("Output shape:", output.shape)  
print("Minimum raw value:", np.min(output))  
print("Maximum raw value:", np.max(output))  

print("Maximum objectness:", np.max(output[:, 4]))  

print("Maximum class score:", np.max(output[:, 5:]))  

max_confidence = 0  

for detection in output:  

    objectness = float(detection[4])  

    scores = detection[5:]  

    class_id = np.argmax(scores)  

    class_score = float(scores[class_id])  

    confidence = objectness * class_score  

    if confidence > max_confidence:  
        max_confidence = confidence  

print("Maximum confidence:", max_confidence)

print("\n========== END DEBUG ==========\n")

print("\nStarting object detection...\n")

--------------------------------

9. Process detections

--------------------------------

boxes = []
confidences = []
class_ids = []

CONFIDENCE_THRESHOLD = 0.10
NMS_THRESHOLD = 0.4

for output in outputs:

for detection in output:  

    scores = detection[5:]  

    class_id = np.argmax(scores)  

    objectness = float(detection[4])  

    confidence = objectness * float(  
        scores[class_id]  
    )  

    if confidence > CONFIDENCE_THRESHOLD:  

        center_x = int(detection[0] * width)  
        center_y = int(detection[1] * height)  

        box_width = int(detection[2] * width)  
        box_height = int(detection[3] * height)  

        x = int(center_x - box_width / 2)  
        y = int(center_y - box_height / 2)  

        boxes.append([  
            x,  
            y,  
            box_width,  
            box_height  
        ])  

        confidences.append(confidence)  
        class_ids.append(class_id)

--------------------------------

10. Remove duplicate detections

--------------------------------

print("Objects found before NMS:", len(boxes))

indexes = cv2.dnn.NMSBoxes(
boxes,
confidences,
CONFIDENCE_THRESHOLD,
NMS_THRESHOLD
)

print("NMS output:", indexes)

--------------------------------

11. Draw bounding boxes

--------------------------------

if len(indexes) > 0:

for i in np.array(indexes).flatten():  

    x, y, box_width, box_height = boxes[i]  

    label = classes[class_ids[i]]  

    confidence = confidences[i]  

    # Draw green rectangle  
    cv2.rectangle(  
        image,  
        (x, y),  
        (x + box_width, y + box_height),  
        (0, 255, 0),  
        2  
    )  

    # Display object name and confidence  
    text = f"{label}: {confidence:.2f}"  

    cv2.putText(  
        image,  
        text,  
        (x, max(y - 10, 20)),  
        cv2.FONT_HERSHEY_SIMPLEX,  
        0.6,  
        (0, 255, 0),  
        2  
    )  

    print(  
        f"Detected: {label} "  
        f"| Confidence: {confidence:.2f}"  
    )

else:

print("No objects detected.")

--------------------------------

12. Save detection result

--------------------------------

OUTPUT_PATH = os.path.join(
BASE_DIR, "screenshots", "detection_result.png"
)

os.makedirs(
os.path.dirname(OUTPUT_PATH),
exist_ok=True
)

cv2.imwrite(OUTPUT_PATH, image)

print("\nDetection result saved at:")
print(OUTPUT_PATH)

--------------------------------

13. Display final image

--------------------------------

cv2.imshow(
"Classroom Object Detection",
image
)

print("\nPress any key to close the window.")

cv2.waitKey(0)

cv2.destroyAllWindows()
