import cv2
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------
# 1. Read the input image
# ---------------------------------------

img = cv2.imread(r"C:\Users\Asus\OneDrive\Pictures\whatsapp image 2025-09-02 at 11.34.26 pm.jpeg")

if img is None:
    print("Error: Image not found!")
    exit()

# Convert BGR to RGB for Matplotlib
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

rows, cols, channels = img.shape

# ---------------------------------------
# 2. Translation
# ---------------------------------------

tx = 100
ty = 50

T = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])

translation = cv2.warpAffine(img, T, (cols, rows))

# ---------------------------------------
# 3. Scaling
# ---------------------------------------

scaling = cv2.resize(
    img, None,
    fx=1.5, fy=1.5,
    interpolation=cv2.INTER_LINEAR
)

# ---------------------------------------
# 4. Rotation
# ---------------------------------------

center = (cols // 2, rows // 2)
angle = 45

R = cv2.getRotationMatrix2D(center, angle, 1)

rotation = cv2.warpAffine(img, R, (cols, rows))

# ---------------------------------------
# 5. Reflection (Flipping)
# ---------------------------------------

horizontal_flip = cv2.flip(img, 1)
vertical_flip = cv2.flip(img, 0)
both_flip = cv2.flip(img, -1)

# ---------------------------------------
# 6. Shearing
# ---------------------------------------

shear_x = 0.5

S = np.float32([
    [1, shear_x, 0],
    [0, 1, 0]
])

shearing = cv2.warpAffine(img, S, (cols, rows))

# ---------------------------------------
# 7. Euclidean Transformation
# ---------------------------------------

theta = np.radians(30)

E = np.float32([
    [np.cos(theta), -np.sin(theta), 0],
    [np.sin(theta),  np.cos(theta), 0]
])

euclidean = cv2.warpAffine(img, E, (cols, rows))

# ---------------------------------------
# 8. Affine Transformation
# ---------------------------------------

src_points = np.float32([
    [0, 0],
    [cols - 1, 0],
    [0, rows - 1]
])

dst_points = np.float32([
    [50, 50],
    [cols - 100, 30],
    [100, rows - 50]
])

A = cv2.getAffineTransform(src_points, dst_points)

affine = cv2.warpAffine(img, A, (cols, rows))

# ---------------------------------------
# 9. Projective Transformation
# ---------------------------------------

src = np.float32([
    [0, 0],
    [cols - 1, 0],
    [0, rows - 1],
    [cols - 1, rows - 1]
])

dst = np.float32([
    [50, 50],
    [cols - 100, 0],
    [0, rows - 100],
    [cols - 50, rows - 50]
])

P = cv2.getPerspectiveTransform(src, dst)

projective = cv2.warpPerspective(img, P, (cols, rows))

# ---------------------------------------
# 10. Transpose
# ---------------------------------------

transpose = cv2.transpose(img)

# ---------------------------------------
# 11. Display all transformations
# ---------------------------------------

images = [
    img,
    translation,
    scaling,
    rotation,
    horizontal_flip,
    vertical_flip,
    shearing,
    euclidean,
    affine,
    projective,
    transpose
]

titles = [
    "Original Image",
    "Translation",
    "Scaling",
    "Rotation",
    "Horizontal Reflection",
    "Vertical Reflection",
    "Shearing",
    "Euclidean Transformation",
    "Affine Transformation",
    "Projective Transformation",
    "Transpose"
]

plt.figure(figsize=(15, 12))

for i in range(len(images)):
    plt.subplot(3, 4, i + 1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()