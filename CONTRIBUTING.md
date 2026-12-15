# Contributing

This repository holds the German lecture notes *Hardwareentwicklung (HWE)*, built as a
[Quarto](https://quarto.org/) book. Corrections, clearer explanations, new figures and new exercises
are all welcome.

## Reporting problems

Every page of the [published book](https://lg-eng.github.io/HWE-Skript/) has a *Report an issue*
link in the sidebar. It opens a GitHub issue with the page already filled in. Use it for wrong
formulas, broken figures or unclear wording. For everything else, open an issue at
<https://github.com/lg-eng/HWE-Skript/issues>.

## Building the book locally

Prerequisites: [Quarto](https://quarto.org/docs/get-started/) 1.10 or newer, Python 3.10 or newer,
Git.

```bash
git clone https://github.com/lg-eng/HWE-Skript.git
cd HWE-Skript

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
quarto preview                  # live preview, reloads on save
quarto render                   # full build into _book/
```

`quarto render` executes the Python code of every chapter, so the first build takes a few minutes.
`_book/` is generated output and is not tracked.

## How the book is put together

- Chapters are listed in `_quarto.yml`. A file that is not listed there is not part of the book.
- `Common/QuartoBookHelpers.qmd` is a shared chunk with the plotting and sympy helpers
  (`MySymbol`, `QBH.print_values`, `QBH.trans_plot`, …). Chapters pull it in with one line:

  ```
  {{< include /Common/QuartoBookHelpers.qmd >}}
  ```

  The leading `/` means *relative to the project root*, so the same line works in every chapter no
  matter how deep it sits in the tree. Do not write `../../` paths — they break silently as soon as
  a chapter moves.
- That chunk also imports `sympy`, `numpy`, `pandas`, `plotly`, `scipy` and `quantiphy` for the
  chapter, which is why chapters can use `Symbol`, `np`, `pd`, `u` and friends without importing
  them themselves.
- Figures are written next to the chapters, into `Grafiken/` subfolders. Rendering regenerates
  them, so avoid committing unrelated figure churn.

## Submitting changes

1. Fork the repository and branch from `main`: `git switch -c fix/wrong-rms-formula`
2. Keep one topic per pull request.
3. Render before you push. `quarto render` must finish without errors and the page you changed must
   look right in `quarto preview`.
4. Open the pull request against `main`. Say what you changed and, for content changes, which source
   you used.

## Licence

The lecture notes are licensed under [CC BY 4.0](LICENSE). By contributing you agree that your
contribution is published under the same licence.
