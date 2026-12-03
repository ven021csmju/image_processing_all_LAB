from PIL import Image
from pylab import *
import mahotas


im_1 = Image.open("images/astronaut.png")
im_2 = Image.open("images/small.jpg")

im_1 = array(im_1)
im_2 = array(im_2) 

im_1 = mahotas.colors.rgb2gray(im_1)


imshow(im_1,cmap='gray')
imshow(im_2,cmap='gray')
show()
