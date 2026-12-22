# The main program
from pathlib import Path
from PIL import Image
import proc, helper


def main():
    # path setup
    in_path = Path('input')
    out_path = Path('output')
    fname = helper.input_file_name()
    # dtype = helper.choose_dichromacy_type()
    in_path = in_path / fname

    # preprocess accordingly in proc.py
    try:
        src_img = Image.open(in_path)
    except Exception:
        print("Unable to open the file. Make sure the path and/or filetype is correct")
        return

    norm_mat = proc.normalize_image(src_img)
    print(norm_mat)
    lin_mat = proc.linearize_rgb_matrix(norm_mat)
    print(lin_mat)


    # simulate using sim.py
    # output using proc.py
    # daltonize using dalton.py
    # output using proc.py


if __name__ == '__main__':
    main()