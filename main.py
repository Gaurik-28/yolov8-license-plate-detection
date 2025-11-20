import cv2
from ultralytics import YOLO
import pytesseract

# Load YOLOv8 model
model = YOLO("best.pt")  # Replace with your trained weights path

# Load image from camera or file
image = cv2.imread("test_car.jpg")  # Replace with actual image capture if needed

# Perform detection
results = model(image)[0]

# Draw bounding boxes and extract text
for box in results.boxes:
    x1, y1, x2, y2 = map(int, box.xyxy[0])
    plate_img = image[y1:y2, x1:x2]
    text = pytesseract.image_to_string(plate_img)
    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(image, text.strip(), (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    print(f"Detected Number Plate: {text.strip()}")

cv2.imshow("Detected", image)
cv2.waitKey(0)
cv2.destroyAllWindows()