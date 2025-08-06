# Ghost Gear 


# Overview

It is a gesture controlled car and the webcam detects your movement which moves the car. 

# Description

I used the NVIDIA Jetson Orin Nano by connecting it to my computer mobile hotspot which connects it to my laptop. 
I had to add all of the updates onto the Jetson to be able to make this work. 
Using a virtual montior was the main thing needed for this or any sort of monitor is a must for this project. 
Using PoseNet, the webcam is able to detext where the persons body is and python converts the movement into an action for the car. 
Words are displayed as well so the user knows what the computer thinks.

# Files

- car.png
- car3.png
- download (1).png
- game4.py
- posenet.tflite
- road.png
- test.py

# Setup
pip install opencv-python
pip install mediapipe
pip install pygame
