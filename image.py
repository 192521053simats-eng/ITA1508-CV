
import cv2

# Read the image
img = cv2.imread(r"C:\Users\yojan\OneDrive\Pictures\Screenshots\Screenshot 2026-12-24 103122.png")

# Display original image
cv2.imshow("Original Image", img)

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Display grayscale image
cv2.imshow("Gray Image", gray)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
