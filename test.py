import tflite_runtime.interpreter as tflite
import numpy as np

interpreter = tflite.Interpreter(model_path="posenet.tflite")
interpreter.allocate_tensors()
input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

print("Input:", input_details)
print("Output:", output_details)
