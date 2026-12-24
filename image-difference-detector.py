import matplotlib.pyplot as plt
from PIL import Image
import numpy as np


image1 = Image.open(r"C:\Users\USER\Downloads\test1.jpeg")
array1 = np.array(image1)

image2 = Image.open(r"C:\Users\USER\Downloads\test100.jpeg")
array2 = np.array(image2)

if array1.shape != array2.shape:
    print("اندازه دو تصویر یکسان نیست!")
    exit()

array2_new = array2.copy()

height, width, channels = array1.shape

block_size = 10

x_count = width // block_size
y_count = height // block_size

list_y = []
list_x = []

for x in range(x_count):
    for y in range(y_count):

        difference = (
            np.mean(
                array1[
                    y * block_size:(y + 1) * block_size,
                    x * block_size:(x + 1) * block_size,
                    :
                ],
                axis=2
            )
            -
            np.mean(
                array2[
                    y * block_size:(y + 1) * block_size,
                    x * block_size:(x + 1) * block_size,
                    :
                ],
                axis=2
            )
        )

        mean_difference = np.mean(np.abs(difference))

        if mean_difference >= 65:
            list_y.append(y * block_size)
            list_x.append(x * block_size)

for i in range(len(list_y)):
    array2_new[
        list_y[i]:list_y[i] + block_size,
        list_x[i]:list_x[i] + block_size,
        :
    ] = [0, 0, 0]

plt.imshow(array2_new)
plt.axis("off")
plt.show()