"""Change map: where the picture changes most, frame to frame (luma difference, blurred). Prints per frame the peak cell and
the share of change in named regions. Usage: python changemap.py CLIP START_FRAME END_FRAME"""
import subprocess, sys
import numpy as np
W, H = 320, 180
clip, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", clip, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
def blur(x, k=9):
    c = np.cumsum(np.cumsum(np.pad(x, k, mode="edge"), 0), 1)
    return (c[2*k:, 2*k:] - c[:-2*k, 2*k:] - c[2*k:, :-2*k] + c[:-2*k, :-2*k])[:H, :W] / (2*k)**2
for n in range(a, b + 1):
    d = blur(np.abs(F[n] - F[n - 1]))
    y, x = np.unravel_index(np.argmax(d), d.shape)
    tot = d.sum() + 1e-6
    top = d[:int(H*0.5), int(W*0.25):int(W*0.75)].sum() / tot      # sky above the window: the gun's path
    flare = d[int(H*0.7):, int(W*0.45):int(W*0.85)].sum() / tot   # bottom right of centre: the pink flare
    print(f"{n:4d} {n/24:6.3f}s peak=({x/W:.2f},{y/H:.2f}) mean={d.mean():5.2f} sky={top:.2f} flare={flare:.2f}")
