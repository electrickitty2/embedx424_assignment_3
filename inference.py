# main.py – OpenMV deployment reference
# EdgeAI Gesture Recognition (INT8 TFLite)

import sensor
import image
import time
import ml
import pyb


from machine import LED


#
# Settings
#
MODEL                = "gesture_float.tflite"
LABELS               = ["NONE", "RIGHT", "LEFT"]
NONE_IDX             = 2
CONFIDENCE_THRESHOLD = 0.3
GESTURE_TIMEOUT_MS   = 3000
TIMEOUT              = 30

led = LED("LED_BLUE")
#
# Load the model
#
# Load model before sensor.reset() so it claims framebuffer memory first
#
net = ml.Model( MODEL, load_to_fb=True)
labels = LABELS

# Configure camera (ML-safe)
#
# Set up the camera just like when the data was captured
#
sensor.reset()                                     # Reset and initialize the sensor.
sensor.set_pixformat(sensor.GRAYSCALE)             # Set pixel format to RGB565 (or GRAYSCALE)
sensor.set_framesize(sensor.B128X128)              # Set frame size to QVGA (320x240)
sensor.set_windowing((96, 96))                     # Set 240x240 window.
sensor.skip_frames(time=2000)                      # Let the camera adjust.
sensor.set_auto_whitebal(False)                    # Control the WB
sensor.set_auto_exposure(False, exposure_us=5000)  # Set exposure


clock = time.clock()

state = "IDLE"
counter = 0

while True:
    clock.tick()
    img = sensor.snapshot()

    probs = net.predict([img])[0][0].tolist()
    cls = probs.index(max(probs))
    confidence = max(probs)

    print("FPS:", clock.fps(), " Confidence:", confidence, " Indx:", cls, " Detect:", labels[cls])

    if (state != labels[cls]) and (counter >= TIMEOUT) :
        led.off()
        print("FPS:", clock.fps(), " Confidence:", confidence, " Indx:", cls, " Detect:", labels[cls])
        state = labels[cls]
        if (state == "NONE"):
            led = LED("LED_BLUE")
        if (state == "RIGHT"):
            led = LED("LED_RED")
            led.on()
        if (state == "LEFT"):
            led = LED("LED_GREEN")
            led.on()
        counter = 0
    else:
        counter = counter + 1
