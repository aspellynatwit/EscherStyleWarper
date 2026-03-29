import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy.ndimage import map_coordinates
import os

# loads the image
path = input("Drag your image here: ").strip()

img = np.array(Image.open(path).convert("RGB"), dtype=np.float32)

# tile image
img = np.tile(img, (4,4,1))
h, w, _ = img.shape

print("Loaded:", os.path.basename(path))

# complex plane
y = np.linspace(-2,2,h, dtype=np.float32)
x = np.linspace(-2,2,w, dtype=np.float32)

X,Y = np.meshgrid(x,y)
W = X + 1j*Y

# choose the formula
print("\nExamples:")
print("np.log(W)")
print("1/W")
print("np.sin(W)")
print("(W-1)/(W+1)")
print("W**2")

formula = input("\nEnter formula: ")

try:
    Z = eval(formula, {"W":W,"np":np})
except Exception as e:
    print("Formula error:",e)
    exit()

# convert the coordinates
map_x = ((Z.real + 2)/4*(w-1)).astype(np.float32)
map_y = ((Z.imag + 2)/4*(h-1)).astype(np.float32)

coords = np.array([map_y, map_x])

# warps the image
output = np.empty_like(img)

for c in range(3):
    output[:,:,c] = map_coordinates(
        img[:,:,c],
        coords,
        order=1,
        mode='wrap'
    )

output = np.clip(output,0,255).astype(np.uint8)

# show
plt.figure(figsize=(10,10))
plt.imshow(output)
plt.axis("off")
plt.title(formula)
plt.show()