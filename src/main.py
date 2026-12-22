# The main program
from pathlib import Path
from PIL import Image
import proc, helper, sim, dalton


def main():
    # path setup
    in_path = Path('input')
    out_path = Path('output')
    fname = helper.input_file_name()
    in_path = in_path / fname
    try:
        src_img = Image.open(in_path).convert("RGB")
    except Exception:
        print("Unable to open the file. Make sure the path and/or filetype is correct")
        return

    dcode = helper.choose_dichromacy_type()
    if (dcode < 1 or dcode > 3):
        print("Invalid range")
        return

    # preprocess accordingly in proc.py
    norm_mat = proc.normalize_image(src_img)
    lin_mat = proc.linearize_rgb_matrix(norm_mat)
    src_img.close()

    # simulate using sim.py
    lsim_mat = sim.get_sim_matrix(lin_mat, dcode)

    # output simulation image
    ssim_mat = proc.delinearize_rgb_matrix(lsim_mat)
    sim_mat = proc.denormalize_image(ssim_mat)
    sim_img = Image.fromarray(sim_mat)
    sim_img.save(out_path / ('sim_' + fname))

    # daltonize using dalton.py
    e = lin_mat - lsim_mat
    e_shift = dalton.shift_error(e, dcode)
    ldal_mat = lin_mat + e_shift

    # output daltonized image
    sdal_mat = proc.delinearize_rgb_matrix(ldal_mat)
    dal_mat = proc.denormalize_image(sdal_mat)
    dal_img = Image.fromarray(dal_mat)
    dal_img.save(out_path / ('corrected_' + fname))

if __name__ == '__main__':
    main()