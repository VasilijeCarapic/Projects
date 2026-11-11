import numpy as np 
import matplotlib.pyplot as plt 
import skimage as ski 

# 1. read image 
def loadImg(img_name, radius): 
    try: 
        img = ski.io.imread(img_name)
        checkImgSize(radius, img)
    except ValueError: 
        print("Invalid Image shape, Exiting...")
        exit(-1)
    return img 

# 2. img dimensions check 
def printImgData(img):

    if (len(img.shape) == 2):
        h, w = img.shape
        ch = "gray" 
    else:
        h, w = img.shape[0], img.shape[1]
        ch = "rgb"
    
    print("h:", h)
    print("w:", w)
    print("grayscale / rgb:", ch)

def checkImgSize(radius, img): 
    h, w = img.shape[0], img.shape[1]

    if h < 2 * radius or w < 2 * radius: 
        raise ValueError


# 3. algorithm implementation 
def ret_Gy(): 
    return np.array([[-1, -2, -1],
                     [0, 0, 0],
                     [1, 2, 1]])

def ret_Gx(): 
    return np.transpose(ret_Gy())

def ret_Ix(img, r, Gx): 
    up = img[:-2*r,:-2*r ] * Gx[0, 0] + img[:-2*r, r : -r] * Gx[0, 1] + img[:-2*r, 2*r:] * Gx[0, 2]
    middle = img[r:-r,:-2*r] * Gx[1, 0] + img[r:-r, r : -r] * Gx[1, 1] + img[r:-r, 2*r:] * Gx[1, 2]
    low = img[2*r: , :-2*r] * Gx[2, 0] + img[2*r: , r : -r] * Gx[2, 1] + img[2*r:, 2*r:] * Gx[2, 2]
    Ix = up + middle + low
    return Ix

def ret_Iy(img, r, Gy):
    up = img[:-2*r,:-2*r ] * Gy[0, 0] + img[:-2*r, r : -r] * Gy[0, 1] + img[:-2*r, 2*r:] * Gy[0, 2]
    middle = img[r:-r,:-2*r] * Gy[1, 0] + img[r:-r, r : -r] * Gy[1, 1] + img[r:-r, 2*r:] * Gy[1, 2]
    low = img[2*r: , :-2*r] * Gy[2, 0] + img[2*r: , r : -r] * Gy[2, 1] + img[2*r:, 2*r:] * Gy[2, 2]
    Iy = up + middle + low
    return Iy

def ret_G(img, r, Gx, Gy):
    Ix = ret_Ix(img, r, Gx)
    Iy = ret_Iy(img, r, Gy)
    G = np.sqrt(Ix ** 2 + Iy ** 2)
    return G

# 4. show image 
def showGradient(G):
    plt.imshow(G, cmap = "gray")
    plt.axis("off")
    plt.savefig("gradient.png")
    plt.show()

# algorithm testing 
radius = 1
img_name = "./lena.tif"
img = loadImg(img_name=img_name, radius=radius)
printImgData(img)

Gx = ret_Gx()
Gy = ret_Gy()

#print("Gx:", Gx)
#print("Gy:", Gy)

G = ret_G(img, radius, Gx, Gy)
showGradient(G)

