# Data-Driven Discovery of Governing Equations with SINDy

Teaching use cases for the Sparse Identification of Nonlinear Dynamics (SINDy)
algorithm, developed as part of a B.Sc. thesis in Communication and Information
Engineering at Hochschule Rhein-Waal.

## Purpose

These notebooks demonstrate how governing equations of dynamical systems can be
recovered directly from measurement data using sparse regression. They are written
as guided lessons for readers with basic Python knowledge and no prior exposure to
equation discovery, and are intended both for self-study and as a basis for
course material.

Both notebooks follow the same structure: explanation, implementation,
visualisation, and a set of exercises at the end.

## Notebooks

| Notebook | System | Focus | Run |
|---|---|---|---|
| `01_damped_oscillator.ipynb` | Damped harmonic oscillator | The full discovery workflow on a simple linear system | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andreaprifti19/SINDy-Teaching-Usecases/blob/main/notebooks/01_damped_oscillator.ipynb) |
| `02_lorenz_system.ipynb` | Lorenz system | Discovery on a nonlinear, chaotic system | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/andreaprifti19/SINDy-Teaching-Usecases/blob/main/notebooks/02_lorenz_system.ipynb) |

Start with notebook 1. Notebook 2 uses the same workflow and refers back to it.

### What each notebook covers

1. Setup
2. The physical system and its equations
3. Generating the data
4. Discovering the equations with SINDy
5. Validation: comparing the discovered model with the true equations and simulating it forward
6. Robustness experiments: measurement noise, data quantity and the candidate library
   (notebook 2 also covers the smoothing window and Ensemble-SINDy)
7. Going further: choosing the threshold from the data (AIC) and Weak SINDy
8. Summary
9. Exercises

## Running the notebooks

**In the browser (recommended):** click an Open in Colab badge above. No
installation required. Then use *Runtime → Run all*.

**Locally:**

```bash
git clone https://github.com/andreaprifti19/SINDy-Teaching-Usecases.git
cd SINDy-Teaching-Usecases
pip install -r requirements.txt
jupyter lab
```

The last cell of each notebook downloads the figures from Colab. Skip it when
running locally; the figures are saved to the repository's `figures/` folder.

**Runtime.** The robustness experiments repeat every setting 50 times, so each
notebook needs several minutes to run. For a quick first look, set `N_TRIALS = 10`
at the start of Section 6 (the numbers will then differ from the ones quoted in the text).

## Reproducibility

- All random numbers use a fixed seed, so a full run gives exactly the numbers
  quoted in the text of the notebooks.
- The package versions are pinned in `requirements.txt`. Each notebook installs
  PySINDy 2.1.0 in its first code cell and prints the versions it runs with.
- All data is simulated inside the notebooks. No external datasets are needed.
- **Colab:** only PySINDy is pinned there. NumPy, SciPy, scikit-learn and
  Matplotlib come from Colab's own installation and change over time. The results
  were checked on three setups (Python 3.11 and 3.13 with the pinned versions, and
  Colab with NumPy 2.4.6) and came out the same, but a future Colab version could
  shift single percentages slightly. For the exact environment, install from
  `requirements.txt`.

### Checking it yourself

`tests/check_reproducibility.py` runs a notebook from the first to the last cell
and compares every printed result and every figure with the outputs stored in the
notebook file:

```bash
pip install -r requirements.txt nbclient ipykernel pillow
python tests/check_reproducibility.py notebooks/01_damped_oscillator.ipynb
python tests/check_reproducibility.py notebooks/02_lorenz_system.ipynb
```

The script ends with exit code 0 if everything is identical. It skips the two
Colab-only cells (package install and figure download).

## Repository structure

```
notebooks/          Guided use cases
figures/            Plots exported from the notebooks (used in the thesis)
tests/              Reproducibility check
requirements.txt    Pinned package versions
LICENSE             MIT licence (code)
LICENSE-CC-BY-4.0   CC BY 4.0 licence (text and figures)
```

## Environment

| Package | Version |
|---|---|
| pysindy | 2.1.0 |
| numpy | 2.1.3 |
| scipy | 1.16.3 |
| scikit-learn | 1.6.1 |
| matplotlib | 3.10.0 |

Developed and tested on Python 3.13 in Google Colab.

## Background and references

The notebooks belong to the B.Sc. thesis *Data-Driven Discovery of Governing
Equations Using Sparse Identification of Nonlinear Dynamics (SINDy): Capabilities,
Limitations and Teaching Applications*. The method and the software they build on:

- Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing
  equations from data by sparse identification of nonlinear dynamical systems.
  *Proceedings of the National Academy of Sciences*, 113(15), 3932–3937.
  https://doi.org/10.1073/pnas.1517384113
- de Silva, B. M., et al. (2020). PySINDy: A Python package for the sparse
  identification of nonlinear dynamical systems from data. *Journal of Open Source
  Software*, 5(49), 2104. https://doi.org/10.21105/joss.02104
- Kaptanoglu, A. A., et al. (2022). PySINDy: A comprehensive Python package for
  robust sparse system identification. *Journal of Open Source Software*, 7(69),
  3994. https://doi.org/10.21105/joss.03994

Each notebook ends with its own full reference list.

## License

- **Code** (the code cells of the notebooks and the files in `tests/`): MIT
  licence, see [`LICENSE`](LICENSE).
- **Text and figures** (the explanations in the notebooks and the images in
  `figures/`): Creative Commons Attribution 4.0 International, see
  [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).

You may reuse and adapt the material, also in your own teaching, as long as you
credit the author.

## Author

Andrea Prifti — B.Sc. Communication and Information Engineering,
Hochschule Rhein-Waal. Supervisor: Prof. Dr. Frank Zimmer.
