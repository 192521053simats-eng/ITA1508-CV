
import cv2

# Read the image
img = cv2.imread(r"C:\Users\yojan\OneDrive\Pictures\Screenshots\Screenshot 2026-12-24 103122.png")

# Display original image
cv2.imshow("Original Image", img)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(img, (15, 15), 0)

# Display blurred image
cv2.imshow("Blurred Image", blur)

cv2.waitKey(0)
cv2.destroyAllWindows()
