"""Render a change-map video: the picture, dimmed, with the frame-to-frame change laid over it in hot yellow.
Usage: python changevid.py IN.mp4 OUT.mp4 [gain]"""
import subprocess, sys
import numpy as np
src, out = sys.argv[1], sys.argv[2]
gain = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0
W, H = 1280, 720
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
def blur(x, k):
    c = np.cumsum(np.cumsum(np.pad(x, k, mode="edge"), 0), 1)
    return (c[2*k:, 2*k:] - c[:-2*k, 2*k:] - c[2*k:, :-2*k] + c[:-2*k, :-2*k])[:x.shape[0], :x.shape[1]] / (2*k)**2
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                      "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
prev = None
for f in F:
    g = f.astype(np.float32).mean(2)
    small = g[::4, ::4]
    if prev is None:
        d = np.zeros_like(small)
    else:
        d = blur(np.abs(small - prev), 3)
    prev = small
    m = np.clip(d * gain / 255.0, 0, 1)
    m = np.kron(m, np.ones((4, 4), np.float32))[:H, :W, None]
    base = f.astype(np.float32) * 0.35
    heat = np.array([255, 214, 40], np.float32)
    o = base * (1 - m) + heat * m
    p.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print("frames", len(F))
