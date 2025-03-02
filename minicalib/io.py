"""Reading poses and reading/writing the calibration result."""
import yaml
import numpy as np


def load_poses(path):
    data = np.load(path)
    return data["cam_pts"], data["base_pts"]


def save_result(path, rotation_xyzw, translation, rms_mm, n_poses):
    result = {
        "method": "kabsch_multi_pose",
        "n_poses": int(n_poses),
        "rms_error_mm": round(float(rms_mm), 2),
        "rotation_xyzw": [round(float(v), 6) for v in rotation_xyzw],
        "translation": [round(float(v), 6) for v in translation],
    }
    with open(path, "w") as f:
        yaml.safe_dump(result, f, sort_keys=True)


def load_result(path):
    with open(path) as f:
        return yaml.load(f, Loader=yaml.FullLoader)
