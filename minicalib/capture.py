"""Live capture from the depth camera. Needs the camera SDK and a camera."""
import pyrealsense2 as rs


def capture_frame():
    pipeline = rs.pipeline()
    pipeline.start()
    try:
        frames = pipeline.wait_for_frames()
        return frames.get_depth_frame()
    finally:
        pipeline.stop()
