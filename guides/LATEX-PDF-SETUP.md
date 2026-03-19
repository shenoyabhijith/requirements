# LaTeX PDF Setup

The build script generates a LaTeX file (`output/requirements-package.tex`) and
attempts to compile it to PDF automatically. This guide covers how to install LaTeX
on Ubuntu 24.04 so that PDF compilation works.

Most students will not need to compile the PDF themselves — the instructor builds
the final package. But if you want to see the PDF locally or iterate on formatting,
follow these steps.

## Install TeX Live on Ubuntu 24.04

```bash
sudo apt update
sudo apt install -y texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended
```

What each package provides:

| Package | What It Includes |
|---------|-----------------|
| `texlive-latex-base` | `pdflatex` compiler |
| `texlive-latex-recommended` | Core LaTeX packages used by most documents |
| `texlive-latex-extra` | `longtable`, `booktabs`, `enumitem`, `fancyhdr`, `titlesec`, `xcolor` |
| `texlive-fonts-recommended` | Standard fonts expected by LaTeX documents |

Verify the install:

```bash
pdflatex --version
```

## Build the PDF

```bash
cd ~/repo/requirements
python3 scripts/build-package.py
```

If `pdflatex` is installed, the build script compiles the PDF automatically. The
output goes to `output/requirements-package.pdf`.

To compile manually (needed if you edit the `.tex` file directly):

```bash
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

Run `pdflatex` twice so the table of contents and page references resolve correctly.

## Alternative: Overleaf (No Install Required)

[Overleaf](https://www.overleaf.com) is a free browser-based LaTeX editor. Use it
if you do not want to install LaTeX locally:

1. Go to [overleaf.com](https://www.overleaf.com) and create a free account
2. Click **New Project** > **Blank Project**
3. Paste the contents of `output/requirements-package.tex` into the editor
4. Click **Recompile**
5. Download the PDF from the right panel

## Optional: VS Code LaTeX Workshop

If you use VS Code and want inline PDF preview:

1. Install LaTeX (the `apt install` step above)
2. Open Extensions (`Ctrl+Shift+X`), search "LaTeX Workshop", install it
3. Open a `.tex` file — it compiles on save with a PDF preview in a side panel
