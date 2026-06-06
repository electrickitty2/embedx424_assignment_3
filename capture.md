# Capture images from openMV camera

## Goals

Capture images from openMV camera for class.

Sequentially capture 50 images of Right, Left, and None.  150 images total.


capture.py is the sample inscript that uses buttons to capture.

Instead, I want a 1 second timer.  Capture 50 Right images 1 per second to files.  The wait 10 seconds and capture 50 Left images to files, one per second.  Wait 10 seconds and capture 50 none images to file at a rate of one per second.  In between the captures, the camera should capture snapshots that are not stored to files.  The program should use some sort of countdown feature.

Read capture.py and write the results to auto_capture.py
