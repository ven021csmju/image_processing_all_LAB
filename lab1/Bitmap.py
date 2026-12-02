from PIL import Image
from pylab import *
import mahotas

im = Image.open("images/rainbow.png")

im_rgb = array(im)

print("Image size:", im.size)

print("Image shape:", im_rgb)

print("Image shape:", im_rgb.shape) #มิติของภาพ

text(230,50,str(im_rgb.shape))

#imshow(im_rgb)

im_R = im_rgb[:,:,0] #Red channel
im_G = im_rgb[:,:,1] #Green channel
im_B = im_rgb[:,:,2] #Blue channel

im_gray = mahotas.colors.rgb2gray(im_rgb) #แปลงภาพเป็น channel เทา

imshow(im_gray, cmap='gray') #แสดงภาพ channel เทา
show()

