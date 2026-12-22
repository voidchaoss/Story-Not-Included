"""Run a project's cue sheet and write its mix: python soundmix.py PROJECT
Writes PROJECT/mix.wav, plus the separate layers in PROJECT/.mix/ for check_sound.py."""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "engine"))
if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): sys.exit(__doc__)
root = os.path.abspath(sys.argv[1]); os.chdir(root); sys.path.insert(0, root); runpy.run_path(os.path.join(root, "mix.py"), run_name="__main__")
