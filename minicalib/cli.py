"""Command line: selftest | solve | capture."""
import argparse
import sys
import time

import numpy as np

from minicalib.io import load_poses, save_result
from minicalib.solver import (
    estimate_rigid_transform,
    matrix_to_quaternion_xyzw,
    rms_error,
    rotation_from_axis_angle,
)


def cmd_selftest(args):
    rng = np.random.default_rng(0)
    src = rng.standard_normal((50, 3))
    r_true = rotation_from_axis_angle([1, 2, 3], 0.7)
    t_true = np.array([0.1, -0.2, 0.3])
    dst = src @ r_true.T + t_true
    r_est, t_est = estimate_rigid_transform(src, dst)
    ok = np.allclose(r_est, r_true, atol=1e-9) and np.allclose(t_est, t_true, atol=1e-9)
    print("selftest OK" if ok else "selftest FAILED")
    return 0 if ok else 1


def cmd_solve(args):
    start = time.time()
    cam_pts, base_pts = load_poses(args.poses)
    n_poses = cam_pts.shape[0]
    src = cam_pts.reshape(-1, 3)
    dst = base_pts.reshape(-1, 3)
    r, t = estimate_rigid_transform(src, dst)
    rms_mm = rms_error(src, dst, r, t) * 1000.0
    save_result(args.out, matrix_to_quaternion_xyzw(r), t, rms_mm, n_poses)
    print(f"solved from {n_poses} poses, rms error {rms_mm:.2f} mm -> {args.out}")
    return 0


def cmd_capture(args):
    from minicalib.capture import capture_frame

    capture_frame()
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="minicalib")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("selftest", help="synthetic check, no hardware").set_defaults(func=cmd_selftest)

    p_solve = sub.add_parser("solve", help="offline solve from saved poses")
    p_solve.add_argument("--poses", default="data/poses.npz")
    p_solve.add_argument("--out", default="result.yaml")
    p_solve.set_defaults(func=cmd_solve)

    sub.add_parser("capture", help="live capture (needs a camera)").set_defaults(func=cmd_capture)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
