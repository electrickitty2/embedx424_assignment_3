import sensor
import time
import os

from machine import LED

# ----------------------------
# Dataset configuration
# ----------------------------
LABELS = ["right", "left", "none"]
SAMPLES_PER_LABEL = 50
CAPTURE_INTERVAL_MS = 1000                         #  1 second(s) per image
WAIT_BETWEEN_MS = 10000                            # 10 second pause between label groups
BASE_PATH = "/flash"


# Configure camera (ML-safe)
#
# Set up the camera
#
sensor.reset()                                     # Reset and initialize the sensor.
sensor.set_pixformat(sensor.GRAYSCALE)             # Set pixel format to RGB565 (or GRAYSCALE)
sensor.set_framesize(sensor.B128X128)              # Set frame size to QVGA (320x240)
sensor.set_windowing((96, 96))                     # Set 240x240 window.
sensor.skip_frames(time=2000)                      # Let the camera adjust.
sensor.set_auto_whitebal(False)                    # Control the WB
sensor.set_auto_exposure(False, exposure_us=5000)  # Set exposure

#
# set up led to know when the capture is
#
led = LED("LED_BLUE")

#
# Clean and create directories
#
# Create directories
for lbl in LABELS:
    path = "%s/%s" % (BASE_PATH, lbl)
    if lbl in os.listdir(BASE_PATH):
        for file in os.listdir(path):
            os.remove("%s/%s" % (path, file))
        os.rmdir(path)
    os.mkdir(path)

# ----------------------------
# Helper: countdown preview
# Keeps sensor active and prints remaining seconds
# ----------------------------


def countdown(seconds, message):
    print(message)
    for i in range(seconds, 0, -1):
        print("  %d..." % i)
        deadline = time.ticks_add(time.ticks_ms(), 1000)
        while time.ticks_diff(deadline, time.ticks_ms()) > 0:
            sensor.snapshot()   # discard — keeps AGC/AEC stable

# ----------------------------
# Auto-capture loop
# ----------------------------


print("=== AUTO CAPTURE MODE ===")
print("Capturing %d images each for: %s" % (SAMPLES_PER_LABEL, ", ".join(LABELS)))

for label in LABELS:
    path = "%s/%s" % (BASE_PATH, label)
    counter = len(os.listdir(path))

    countdown(10, "\n>>> GET READY FOR: %s (starting in 10 s)" % label)

    print(">>> CAPTURING %s (%d images)..." % (label, SAMPLES_PER_LABEL))

    captured = 0
    while captured < SAMPLES_PER_LABEL:
        # ----------------
        # Capture picture
        # ----------------
        led.on()
        time.sleep_ms(150)
        img = sensor.snapshot()
        led.off()
        filename = "%s/%03d.pgm" % (path, counter)
        img.save(filename)

        print("Saved: %s  (%d/%d)" % (filename, captured + 1, SAMPLES_PER_LABEL))
        counter += 1
        captured += 1

        if captured < SAMPLES_PER_LABEL:
            # Fill the remaining interval with preview snapshots
            deadline = time.ticks_add(time.ticks_ms(), CAPTURE_INTERVAL_MS)
            while time.ticks_diff(deadline, time.ticks_ms()) > 0:
                sensor.snapshot()

print("\n=== CAPTURE COMPLETE ===")
print("Images saved to %s" % BASE_PATH)
