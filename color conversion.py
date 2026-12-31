import cv2
img=cv2.imread(r"c:\Users\Asus\OneDrive\Pictures\whatsapp image 2025-09-02 at 11.34.26 pm.jpeg ")
if img is None:
    print("Error:Image not found!")
else:
    gray_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    cv2.imshow("Original colour Image",img) 
    cv2.imshow("GrayScale Image",gray_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()