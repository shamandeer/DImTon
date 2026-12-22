# For input helpers
from pathlib import Path

def input_file_name():
    fname = input("Input image file path relative to input directory: ")
    return fname

def choose_dichromacy_type():
    print("Types of dichromacy")
    print("1. Protanopia")
    print("2. Deuteranopia")
    print("3. Tritanopia")
    dtype = int(input("Input type within range (1-3): "))
    return dtype