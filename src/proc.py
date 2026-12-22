# For image processing
from PIL import Image
from pathlib import Path
import numpy as np

def normalize_image(img: Image.Image):
    img_arr = np.array(img, dtype=np.float64) / 255.0
    return img_arr

def denormalize_image(arr: np.ndarray):
    return np.round(np.clip(arr, 0.0, 1.0) * 255.0).astype(np.uint8)

def inverse_cctf(V: np.float64):
    if (V <= 0.04045):
        return (V / 12.92)
    return ((V + 0.055) / 1.055)**2.4

def linearize_rgb_matrix(img_arr: np.ndarray):
    inv_func = np.vectorize(inverse_cctf)
    return inv_func(img_arr)

def cctf(v: np.float64):
    if (v <= 0.0031308):
        return v * 12.92
    return (1.055 * v)**(1 / 2.4) - 0.055

def delinearize_rgb_matrix(img_arr: np.ndarray):
    func = np.vectorize(cctf)
    return func(img_arr)