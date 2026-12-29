# The Ways of Superstitions: 3D R&D archive (paused 2026-12-12)

The founder paused the Pixar-style 3D look because episodes need to be produced quickly. Episodes continue in the 2D engine.
Everything needed to resume is here.

- Research doc: https://claude.ai/artifact/Qn14WWtnNKeLmRWW9K91wB
- kaalu3d_test.mp4: 12 s of 3D Kaalu acting in the real lab scene (2D set + 3D cat + lip-sync), episode 1 at 49.4-61.4 s.
- renders/: Kaalu poses, first-pass Tara/Pappu/Dadi, arm-pose test, 2D vs 3D comparison.
- code/: kaalu3d.py (posable 3D Kaalu), people3d.py (posable humans, WIP), anim_test.py (composite test), kaalu_test.py (first test).

How to run: `pip install bpy praat-parselmouth` (Blender 5.3 as a Python module, free), then `python3 kaalu3d.py`.
Speed: Cycles on 4 CPUs, 540x960, 10-14 samples + denoise = 3.5-6 s per frame, so a 2:48 episode takes 6-9 hours.
Next steps if resumed: finish the humans' clothes and faces, add a 3D actor type to wos/engine.py that renders each
character as an RGBA layer, render on twos to halve time, or render on a PC with a GPU.
