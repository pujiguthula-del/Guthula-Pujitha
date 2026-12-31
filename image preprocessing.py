import cv2
img_path=cv2.imread(r"Cc:\Users\Asus\OneDrive\Pictures\whatsapp image 2025-09-02 at 11.34.26 pm.jpeg")
if img_path is None:
    print("Error:Image not found!")
else:
    cv2.imshow("My Image",img_path)    
    cv2.waitKey(0)
    cv2.destroyAllWindows()