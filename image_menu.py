import cv2
from PIL import Image
import numpy as np

#load image
image_path = input("Enter the path to the image: ").strip()
image_path = image_path.replace("\\", "\\\\")
img = cv2.imread(image_path)
if img is None:
    print("Image not found or unable to load.")
    exit()
print("Image loaded successfully.")

#Menu
def menu():
    print("\nChoose an option:")
    print("1. Display Original Image")
    print("2. Display Transposed Image")
    print("3. Display a Scaled Image")
    print("4. Display a Rotated Image")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    return choice


while True:
    choice = menu()

    if choice == "1":
     cv2.imshow("Original Image", img)
     cv2.imwrite("original_image.jpg", img)
    
    
    elif choice == "2":
      transposed_img = cv2.transpose(img)
      cv2.imshow("Transposed Image", transposed_img)
      cv2.imwrite("transposed_image.jpg", transposed_img)
      
    elif choice == "3":
      width = int(input("Enter the new width: "))
      height=int(input("Enter the new height: "))
      scaled_img = cv2.resize(img, (width, height))
      cv2.imshow("Scaled Image", scaled_img)
      cv2.imwrite("scaled_image.jpg", scaled_img)
      
    elif choice == "4":     
      angle = float(input("Enter the rotation angle: "))
      (h,w) = img.shape[:2]
      center = (w//2,h//2)
      M = cv2.getRotationMatrix2D(center, angle, 1.0)
      rotated_img = cv2.warpAffine(img, M, (w,h))
      cv2.imshow("Rotated Image", rotated_img)
      cv2.imwrite("rotated_image.jpg", rotated_img)
      
    elif choice == "5":
      print("Exiting...")
      break
    else:
      print("Invalid choice.")

cv2.waitKey(0)
cv2.destroyAllWindows()