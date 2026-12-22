# For daltonization
import numpy as np
r_prot = np.array([[0, 0, 0], [0.7, 1, 0], [0.7, 0, 1]])
r_deut = np.array([[1, 0.7, 0], [0, 0, 0], [0, 0.7, 1]])
r_trit = np.array([[1, 0, 0.7], [0, 1, 0.7], [0, 0, 0]])

def shift_error(e: np.ndarray, d_type: int):
    match (d_type):
        case 1:
            return e @ r_prot.T
        case 2:
            return e @ r_deut.T
        case 3:
            return e @ r_trit.T