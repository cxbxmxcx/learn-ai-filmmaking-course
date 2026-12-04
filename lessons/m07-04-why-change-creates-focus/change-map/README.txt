CHANGE MAP SCRIPTS
Learn AI Filmmaking, lesson 7.4. Short Python scripts, not AI. They need Python 3 with numpy, and ffmpeg on your PATH.

changemap.py: the numbers. For each frame from START to END, where the picture changes most from the frame before (the peak, as
fractions across and down), and how much the whole frame changed on average.
    python changemap.py YOUR-CUT.mp4 START_FRAME END_FRAME
Frame n is n / fps seconds into the clip (at 24 fps, frame 82 is 3.417 s). Turn the peak's fractions into "% from left, % from top"
for template 1. (The sky= and flare= columns are regions we watched in Burnout; ignore or change them for yours.)

changevid.py: the picture. Your cut, dimmed, with the frame-to-frame change laid over it in yellow: the brighter, the more change.
    python changevid.py YOUR-CUT.mp4 MAP.mp4 6
The last number is the gain; raise it if your map is too dark.

You can also ask the assistant in Claude Code to run them for you on a render from Resolve.
