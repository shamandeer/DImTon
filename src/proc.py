# For image processing
from PIL import Image
from pathlib import Path
import numpy as np

def normalize_image(img: Image.Image):
    img_arr = np.array(img, dtype=np.float64) / 255.0
    return img_arr

def inverse_cctf(V: np.float64):
    if (V <= 0.04045):
        return (V / 12.92)
    return ((V + 0.055) / 1.055)**2.4

def linearize_rgb_matrix(img_arr: np.ndarray):
    inv_func = np.vectorize(inverse_cctf)
    return inv_func(img_arr)