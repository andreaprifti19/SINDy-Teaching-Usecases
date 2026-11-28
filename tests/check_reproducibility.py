"""Reproducibility check for the teaching notebooks.

Runs a notebook from the first to the last cell in the current Python environment and
compares every printed output and every figure with the outputs stored in the notebook file.

Usage (from the repository root, in an environment built from requirements.txt):
    pip install nbclient ipykernel pillow
    python tests/check_reproducibility.py notebooks/01_damped_oscillator.ipynb
    python tests/check_reproducibility.py notebooks/02_lorenz_system.ipynb

The script exits with code 0 if everything is identical and with code 1 otherwise.
"""
import base64, copy, io, os, platform, sys, time

import nbformat
import numpy as np
from nbclient import NotebookClient
from PIL import Image

path = sys.argv[1]
kernel = sys.argv[2] if len(sys.argv) > 2 else "python3"
stored = nbformat.read(path, as_version=4)

# Two cells only work in Google Colab (package install, figure download). They are skipped.
nb, skipped = copy.deepcopy(stored), []
for i, cell in enumerate(nb.cells):
    if cell.cell_type == "code" and ("!pip" in cell.source or "google.colab" in cell.source):
        cell.source, _ = "pass", skipped.append(i)

start = time.time()
# Run inside the notebook's own folder, so that its figures go to ../figures as usual.
NotebookClient(nb, timeout=3600, kernel_name=kernel,
               resources={"metadata": {"path": os.path.dirname(os.path.abspath(path))}}).execute()
runtime = time.time() - start


def printed(cell):
    """All text a code cell printed."""
    return "".join(o.get("text", "") for o in cell.get("outputs", [])
                   if o.get("output_type") == "stream" and o.get("name") == "stdout")


def figures(cell):
    """All figures of a code cell as pixel arrays."""
    return [np.asarray(Image.open(io.BytesIO(base64.b64decode(o["data"]["image/png"]))).convert("RGB"))
            for o in cell.get("outputs", []) if "image/png" in o.get("data", {})]


n_text = same_text = n_fig = same_fig = 0
problems = []
for i, (old, new) in enumerate(zip(stored.cells, nb.cells)):
    if old.cell_type != "code" or i in skipped:
        continue
    if printed(old) or printed(new):
        n_text += 1
        if printed(old) == printed(new):
            same_text += 1
        else:
            problems.append(f"cell {i}: printed output differs")
    old_figs, new_figs = figures(old), figures(new)
    if len(old_figs) != len(new_figs):
        problems.append(f"cell {i}: number of figures differs")
    for a, b in zip(old_figs, new_figs):
        n_fig += 1
        if a.shape == b.shape and (a == b).all():
            same_fig += 1
        else:
            problems.append(f"cell {i}: figure differs")

print(f"{path}  (Python {platform.python_version()}, {runtime:.0f} s)")
print(f"  printed outputs identical: {same_text} of {n_text}")
print(f"  figures identical:         {same_fig} of {n_fig}")
for p in problems:
    print("  " + p)
sys.exit(1 if problems else 0)
