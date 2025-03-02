# minicalib

A tiny camera-to-robot calibration tool (practice project).

Two stages, so the hardware part and the math part are independent:

- `capture`: live, needs a depth camera and its SDK.
- `solve`: offline, loads saved poses and writes `result.yaml`.
- `selftest`: synthetic data, checks the solver works. No hardware.

## Setup
```
pip install -r requirements.txt
```

## Usage
```
python -m minicalib selftest
python -m minicalib solve --poses data/poses.npz --out result.yaml
python -m minicalib capture        # needs a camera
```

`data/result.yaml` is the result from the last good run on the saved poses.
