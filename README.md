# Generalized Additive Models in Python

A free, interactive course on Generalized Additive Models (GAMs) in Python. Every exercise runs real Python **in the browser** with [Pyodide](https://pyodide.org) and [pyGAM](https://github.com/dswah/pyGAM): readers press **Run Code** and see the output and plots right away, with hints, solutions, answer checking and multiple-choice questions at each step.

**Course website:** https://omarelmakkaoui.github.io/gams-in-python-course/

This is a Python adaptation of [GAMs in R](https://noamross.github.io/gams-in-r-course/) by [Noam Ross](https://www.noamross.net/) ([source](https://github.com/noamross/gams-in-r-course)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It keeps his course's structure, explanations, datasets, design and several figures, rewritten for Python and reorganised into eight chapters:

1. Introduction to Generalized Additive Models
2. Basis Functions and Smoothing
3. Multivariate GAMs
4. Interpreting and Visualizing GAMs
5. Model Checking and Concurvity
6. Spatial GAMs and Surfaces
7. Interactions: Categories and Tensors
8. Logistic GAMs for Classification

## How it is built

| Path | What it holds |
|---|---|
| `chapters/chapterN.md` | Chapter text, with `<exercise>`, `<codeblock>`, `<choice>` and `<slides>` blocks (same format as the original course) |
| `slides/*.md` | Slide decks: slides separated by `---`, narration after `Notes:` |
| `exercises/` | `exc_XX_YY.py` starting code, `solution_XX_YY.py`, `test_XX_YY.py` answer checks, optional hidden `setup_XX_YY.py` |
| `static/assets/` | Site CSS/JS, datasets (`data/`), slide figures (`images/`), pyGAM wheels, and `gamtools.py` |
| `docs/` | The built site, served by GitHub Pages. **Do not edit by hand.** |

`gamtools.py` adds helpers that mirror mgcv functions pyGAM lacks: `plot_gam()` (`plot.gam`), `gam_check()` (`gam.check`), `concurvity()` (simplified), `vis_gam()` (`vis.gam`) and `gam_sim()` (`gamSim(1)`).

### Rebuild the site

```bash
pip install markdown pygam pandas matplotlib scipy
python scripts/check_exercises.py   # run every solution and test natively
python scripts/make_figures.py      # regenerate slide figures
python build.py                     # write docs/
```

### Publishing

In the repository settings, under **Pages**, choose *Deploy from a branch*, branch `main`, folder `/docs`.

## Data

`mcycle` (R package MASS), `mpg` (gamair), `meuse` (sp) and `csale` / `new_credit_data` (from the original course), converted to CSV. In `mpg`, dots in column names were replaced by underscores and 10 cars with missing values were dropped.

## License

Course content (text, slides, exercises, figures): [CC BY 4.0](LICENSE), as the original course. Please credit Noam Ross's *GAMs in R* and this adaptation. Site code (`build.py`, `static/assets/course.js`, `static/assets/course.css`, `gamtools.py`, `scripts/`): MIT. The bundled pyGAM (Apache 2.0), progressbar2 and python-utils (BSD) wheels keep their own licenses.
