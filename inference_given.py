# main.py – OpenMV deployment reference
# EdgeAI Gesture Recognition (INT8 TFLite)

import sensor, image, time, tf, pyb

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.B64X64)
sensor.skip_frames(time=2000)

net = tf.load("gesture_int8.tflite", load_to_fb=True)
labels = ["NONE", "LEFT", "RIGHT"]

clock = time.clock()

state = "IDLE"

while True:
    clock.tick()
    img = sensor.snapshot()

    for obj in net.classify(img):
        probs = obj.output()
        cls = probs.index(max(probs))
        confidence = max(probs)

        if state == "IDLE" and cls != 0 and confidence > 0.8:
            state = labels[cls]

        elif state in ["LEFT", "RIGHT"] and cls == 0:
            print("Gesture detected:", state)
            state = "IDLE"

        print("FPS:", clock.fps(), "State:", state)
