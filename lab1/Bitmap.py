from PIL import Image
from pylab import *
import mahotas


im = Image.open("images/astronaut.png")

im_rgb = array(im)

print("Image size:", im.size)

print("Image shape:", im_rgb) #แสดง NumPy array บนจอแสดงผลเป็นภาพ 

print("Image shape:", im_rgb.shape) #มิติของภาพ

text(230,50,str(im_rgb.shape))

#imshow(im_rgb)

im_R = im_rgb[:,:,0] #Red channel
im_G = im_rgb[:,:,1] #Green channel
im_B = im_rgb[:,:,2] #Blue channel

im_g = mahotas.colors.rgb2gray(im_rgb) #แปลงภาพเป็น channel เทา

im_small = mahotas.imresize(im_rgb, 0.5) #ย่อภาพลง 50%
imshow(im_small,cmap='gray') #แสดงภาพ channel เทา
show()

