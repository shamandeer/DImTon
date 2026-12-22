# For simulation
import numpy as np

# projection constants for protanopia and deuteranopia
prot_proj = np.array([[0, 2.02344, -2.52581], [0, 1, 0], [0, 0, 1]], dtype=np.float64)
deut_proj = np.array([[1, 0, 0], [0.494207, 0, 1.24827], [0, 0, 1]], dtype=np.float64)
rgb_to_lms = np.array([[17.8824, 43.5161, 4.11935], [3.45565, 27.1554, 3.86714], [0.0299566, 0.184309, 1.46709]], dtype=np.float64)
lms_to_rgb = np.linalg.inv(rgb_to_lms)
ee = rgb_to_lms @ np.array([1, 1, 1])

a_high_xyz = np.array([0.1649, 0.061, 0.0])
a_low_xyz = np.array([0.05795001, 0.1693, 0.6162])
rgb_to_xyz = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
xyz_to_rgb = np.linalg.inv(rgb_to_xyz)

def get_sim_matrix(mat: np.ndarray, d_type: int):
    match (d_type):
        case 1:
            t = lms_to_rgb @ prot_proj @ rgb_to_lms
        case 2:
            t = lms_to_rgb @ deut_proj @ rgb_to_lms
        case 3:
            q = mat @ rgb_to_lms.T
            l, m = q[..., 0], q[..., 1]
            n_high = np.cross(ee, rgb_to_lms @ xyz_to_rgb @ a_high_xyz)
            n_low = np.cross(ee, rgb_to_lms @ xyz_to_rgb @ a_low_xyz)
            mask = m * ee[0] < ee[1] * l
            n = np.where(mask[..., None], n_high, n_low)
            s = -(n[..., 0] * l + n[..., 1] * m) / n[..., 2]
            return np.stack((l, m, s), axis=2) @ lms_to_rgb.T 
    return mat @ t.T