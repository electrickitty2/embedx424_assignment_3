
# Goal - Dataset load and preprocessing

I am taking a class using CoLab to make an image classification program.  I have this code so far that is to process the .pgm files.

python'''
import os
import numpy as np
from PIL import Image

LABELS = {"NONE": 0, "LEFT": 1, "RIGHT": 2}

def load_dataset(root_dir):
    X, y = [], []
    for label, idx in LABELS.items():
        folder = os.path.join(root_dir, label)
        for fname in os.listdir(folder):
            img = Image.open(os.path.join(folder, fname))
            arr = np.array(img, dtype=np.float32)

            # TODO: normalize image to [0,1]
            # TODO: append to X
            # TODO: append to y

    return np.array(X), np.array(y)

# TODO: load dataset
'''

What do I do for the first TODO:?
