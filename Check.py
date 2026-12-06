import glob, numpy as np

files = sorted(glob.glob("laps/*.npz"))
if not files:
    print("No laps found. Run record.py first, from this folder.")

for name in files:
    d = np.load(name)
    print(name, d["frames"].shape, d["actions"].shape)