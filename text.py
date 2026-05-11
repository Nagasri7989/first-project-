import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load image
image = cv2.imread("images/sample.jpg")

# Convert BGR to RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Resize image
image_rgb = cv2.resize(image_rgb, (500, 500))

# Display image
plt.imshow(image_rgb)
plt.title("Input Image")
plt.axis("off")
plt.show()