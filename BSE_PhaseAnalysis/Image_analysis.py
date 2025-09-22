import matplotlib.pyplot as plt 
from skimage.color import rgb2gray
import numpy as np
#from microfilm.microplot import microshow
from skimage.morphology import dilation, erosion 
from skimage.filters import threshold_multiotsu ,threshold_otsu 
from skimage import img_as_ubyte
import matplotlib.pyplot as plt 


def grey_scale(image,crop):
    '''
    Function to take image , then convert to numpy array 

    Arguments:
    Image(tif)
    crop(int): crop image from 0 to crop 

  

    Returns:
    grey scale array
    '''
    
    crop_img = image[0:crop,0:crop,:].astype(np.float32) #crop then convert image to float 32 datatype 

    # Extract channel of interest
    gs_channel = crop_img[:, :, 0]

    #convert from rgb to gray scale
    
    gray =rgb2gray(crop_img)
    

    return gray

def myimshow(image):
    fig ,ax = plt.subplots(1,1,figsize= (5,5))
    ax.set_axis_off()
    plt.imshow(image,cmap='gray')


def scaleBar(image ,location = None, color = 'white' ):


    scalebar_image = microshow(images=image , fig_scaling= 10, unit ='um', scalebar_size_in_units=50, scalebar_unit_per_pix=0.116, scalebar_font_size=40,
        
    label_text='A', label_font_size=0.1 , label_color=color, scalebar_color= color )
    
    if location: 
        scalebar_image.savefig(location, bbox_inches = 'tight', pad_inches = 0, dpi=600)


### Morphological operations

circle = np.array([[0,1,0],
                   [1,1,1],
                   [0,1,0]])



def multi_dil(im, num ,element = circle):
    for i in range(num):
        im = dilation(im , element)
    return im
def multi_ero(im, num , element= circle):
    for i in range(num):
        im = erosion(im , element)
    return im



### Thresholding operations 

def multi_otsu(image,n_class):
    thresholds= threshold_multiotsu(image, classes = n_class) 
    regions_blur = np.digitize(image, bins = thresholds)

    output_ubyte = img_as_ubyte(regions_blur)
    return thresholds ,output_ubyte , regions_blur

def otsu(im_blur_SE):
    otsu_thresh = threshold_otsu(im_blur_SE)
    binary = im_blur_SE > otsu_thresh
    return otsu_thresh, binary


#Imshow two figures side by side 

def comp_two(image1 = '',name1 = 'Secondary Electron',  image2 = '' , name2 = 'Back scattered', type = '' , cmap = 'gray'):
    fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(10, 5))

    ax[0].imshow(image1 , cmap = cmap)
    ax[0].set_title(name1)
    ax[0].axis('off')

        
    ax[1].imshow(image2 , cmap = cmap)
    ax[1].set_title(name2)
    ax[1].axis('off')



#saving functions 
def mysavefig(image, destination ,format = 'jpg', cmap = 'gray' ):

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.imshow(image, cmap=cmap)
    ax.axis('off')
    if format == 'jpg':
        plt.savefig(r'Results/JPG/' +destination + '.jpg' ,  dpi = 600 , bbox_inches='tight', pad_inches=0)
    else :
        plt.savefig (r'Results/SVG/' +destination + '.svg' ,  dpi = 600 , bbox_inches='tight', pad_inches=0)
    

