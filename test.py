from PIL import Image
import matplotlib.pyplot as plt #Library Matrix plotlib 
import numpy as np
from pylab import * 
import mahotas
import cv2                      #This is openCV 

print("Pillow:", Image.__version__)
print("NumPy:", np.__version__)
print("Matplotlib:", plt.matplotlib.__version__)
print("Mahotas:", mahotas.__version__)
print("OpenCV:", cv2.__version__)
