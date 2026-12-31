import cv2
img=cv2.imread(r"c:\Users\Asus\OneDrive\Pictures\whatsapp image 2025-09-02 at 11.34.26 pm.jpeg")
if img is None:
    print("Image not found")
else:
    complement=255-img
    cv2.imshow("Original Image",img)
    cv2.imshow("Complement Image",complement)
    cv2.waitKey(0)
    cv2.destroyAllWindows()