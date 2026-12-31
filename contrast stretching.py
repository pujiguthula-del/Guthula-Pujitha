import cv2
import numpy as np
img=cv2.imread(r"c:\Users\Asus\OneDrive\Pictures\whatsapp image 2025-09-02 at 11.34.26 pm.jpeg",0)
if img is None:
    print("Image n ot found!")
else:
    r_min=np.min(img)
    r_max=np.max(img)
    stretched=((img-r_min)/(r_max-r_min)*255).astype(np.uint8)
    cv2.imshow("Original Image",img)
    cv2.imshow("Contrast Stretched Image",stretched)
    cv2.waitKey(0)
    cv2.destroyAllWindows()    