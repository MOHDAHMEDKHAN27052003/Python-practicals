import numpy as np
import matplotlib.pyplot as plt
pixels = np.array([
 [0,0,1,1,0,0],
 [0,1,0,0,1,0],
 [1,0,1,1,0,1],
 [1,0,0,0,0,1],
 [0,1,0,0,1,0],
 [0,0,1,1,0,0]
])
plt.imshow(pixels, cmap="gray", vmin=0, vmax=1)
plt.title("Binary Pixel Art")
plt.axis("off")
plt.show()