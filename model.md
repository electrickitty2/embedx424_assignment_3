
## 5. Model Definition
📌 **How to Construct the Neural Network**

In this assignment, you are not designing a general-purpose neural network.
You are building a very small, efficient classifier that must run on an embedded device with strict memory and compute limits.

Because of these constraints, the network structure is intentionally simple and follows a proven pattern for tiny vision models.

🧠 **What the network needs to do**

Your neural network must:

1. Accept a 64×64 grayscale image
2. Extract simple visual features (edges, motion patterns)
3. Combine those features into a compact representation
4. Output three probabilities:

- NONE
- LEFT
- RIGHT

To do this efficiently, we use a Convolutional Neural Network (CNN).

🧩 **Required building blocks (in order)**

Your model should contain the following components in this order:

---
1️⃣ **Input layer (implicit or explicit)**

- The input to the network is a 64×64 image with one channel.
- In Keras, this is usually specified once at the start:

`layers.Input(shape=(64, 64, 1))`


Why this exists
- Tells the network the shape of incoming data
- Required for model conversion and deployment

2️⃣ **First convolution layer (feature extraction)**

`layers.Conv2D(8, (3, 3), activation="relu")`

What it does
- Slides small 3×3 filters across the image
- Detects simple patterns like:
  - edges
  - corners
  - motion direction hints

Why only 8 filters
- Embedded systems have limited memory
- Fewer filters = fewer parameters = smaller model

3️⃣ **Downsampling (reduce size, increase robustness)**

`layers.MaxPooling2D()`

What it does
- Reduces spatial resolution
- Keeps the strongest features
- Makes the model more tolerant to small shifts

Why this matters
- Reduces computation
- Prevents overfitting
- Essential for embedded performance

4️⃣ **Second convolution layer (higher-level features)**

`layers.Conv2D(16, (3, 3), activation="relu")`

What it does
- Combines simple features into more meaningful ones
- Learns patterns related to motion direction

Why 16 filters
- Slightly more expressive than the first layer
- Still small enough for OpenMV

5️⃣ **Global Average Pooling (critical for embedded)**

`layers.GlobalAveragePooling2D()`

What it does
- Converts feature maps into a single feature vector
- Replaces large fully connected layers

Why this is important
- Dramatically reduces parameter count
- Improves generalization
- Common in production EdgeAI models

⚠️ **This layer is one of the main reasons the model fits on OpenMV.**

6️⃣ **Output layer (classification)**

`layers.Dense(3, activation="softmax")`

What it does
- Produces one probability per class
- Ensures outputs sum to 1.0

Why 3 outputs
- One for each gesture class

🧪 **Putting it all together**

Your final model should conceptually look like this:
```
Input (64×64×1)
 ↓
Conv2D (8 filters)
 ↓
MaxPooling
 ↓
Conv2D (16 filters)
 ↓
GlobalAveragePooling
 ↓
Dense (3 outputs)
```

*This is not arbitrary — it is a standard, well-tested pattern for tiny vision models.*


Python'''

import tensorflow as tf
from tensorflow.keras import layers, models

# TODO: define a small CNN

model = models.Sequential([
    # TODO
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

'''
