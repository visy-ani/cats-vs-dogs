from matplotlib import pyplot
from matplotlib.pyplot import imread
import os

# Path to the dog images folder
dog_folder = 'dataset/train/dog/'

# Plot first 9 dog images
pyplot.figure(figsize=(8, 8))
for i, filename in enumerate(os.listdir(dog_folder)[:15]):
    filepath = os.path.join(dog_folder, filename)
    image = imread(filepath)
    pyplot.subplot(4, 4, i + 1)
    pyplot.imshow(image)
    pyplot.axis('off')
    pyplot.title(f'Dog {i+1}')

pyplot.tight_layout()
pyplot.show()
