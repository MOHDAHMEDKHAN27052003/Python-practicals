import cv2

# Step 1: Read the image from disk
image = cv2.imread("sample.jpg")

# Step 2: Validate that the image loaded correctly
if image is None:
    print("Image not found. Check the file path.")
else:
    # Step 3: Inspect dimensions (Height, Width, Channels)
    print("Original dimensions:", image.shape)

    # Step 4: Resize to fixed 300x200 pixels
    resized = cv2.resize(image, (300, 200))

    # Step 5: Display the resized image in a window
    cv2.imshow("Resized Image", resized)
    cv2.waitKey(0)              # Wait until a key is pressed
    cv2.destroyAllWindows()     # Close all OpenCV windows