
import cv2

# Read the image
img = cv2.imread(r"C:\Users\yojan\OneDrive\Pictures\Screenshots\Screenshot 2026-12-24 103122.png")

# Display original image
cv2.imshow("Original Image", img)

# Convert image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Canny edge detection
edges = cv2.Canny(gray, 100, 200)

# Display outline image
cv2.imshow("Outline Image", edges)

# Save the outline image
cv2.imwrite(r"C:\Users\yojan\OneDrive\Pictures\Screenshots\outline_image.png", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()
