# For simulation
import numpy as np

# projection constants for protanopia and deuteranopia
prot_proj = np.array([[0, 2.02344, -2.52581], [0, 1, 0], [0, 0, 1]], dtype=np.float64)
deut_proj = np.array([[1, 0, 0], [0.494207, 0, 1.24827], [0, 0, 1]], dtype=np.float64)
rgb_to_lms = np.array([[17.8824, 43.5161, 4.11935], [3.45565, 27.1554, 3.86714], [0.0299566, 0.184309, 1.46709]], dtype=np.float64)
lms_to_rgb = np.linalg.inv(rgb_to_lms)

def get_sim_matrix(vec: np.ndarray, d_type: int):
    match (d_type):
        case 1:
            t = lms_to_rgb @ prot_proj @ rgb_to_lms
        case 2:
            t = lms_to_rgb @ deut_proj @ rgb_to_lms
    return vec @ t.T