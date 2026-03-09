# LaTeX PDF Setup

The build script generates a LaTeX file (`output/requirements-package.tex`) that
produces a professional, print-ready PDF of the full requirements package. This
guide covers how to compile it.

## Quickest Option: Overleaf (No Install Required)

[Overleaf](https://www.overleaf.com) is a free browser-based LaTeX editor. This
is the fastest way to see the PDF without installing anything.

1. Go to [overleaf.com](https://www.overleaf.com) and create a free account
2. Click **New Project** > **Blank Project**, give it a name
3. Delete the default content in the editor
4. Open `output/requirements-package.tex` from your local machine in a text
   editor, select all, and paste it into the Overleaf editor (replacing the
   default content)
5. Click the **Recompile** button (green button)
6. The PDF appears in the right panel — click the download icon to save it

This is the recommended approach if you just want to see the output once or
share a PDF with the team. No LaTeX installation needed.

---

## Local Installation

If you want to compile the PDF locally (faster iteration, offline use), install
a LaTeX distribution for your platform.

### Windows: MiKTeX

[MiKTeX](https://miktex.org) is the easiest LaTeX distribution for Windows. It
automatically downloads missing packages the first time you compile.

1. Download from [miktex.org/download](https://miktex.org/download)
2. Run the installer and choose "Install just for me"
3. When prompted, set **"Install missing packages on-the-fly"** to **Yes** —
   this is critical so you never have to manually find packages
4. Open a new terminal and verify:

```powershell
pdflatex --version
```

**Compile the package:**

```powershell
cd path\to\requirements
python scripts/build-package.py
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

> Run `pdflatex` twice so that the table of contents and page references are
> correct.

MiKTeX also installs **TeXworks**, a simple GUI editor. You can open the `.tex`
file in TeXworks, select "pdfLaTeX" from the dropdown, and click the green play
button to compile.

### macOS: MacTeX

**Full install (recommended):**

Download from [tug.org/mactex](https://www.tug.org/mactex/) (~5 GB). This
includes everything — all packages, TeXShop editor, and tools. Nothing else to
configure.

**Lightweight install via Homebrew:**

```bash
brew install --cask basictex
```

Then restart your terminal and install the packages our template uses:

```bash
sudo tlmgr update --self
sudo tlmgr install longtable booktabs enumitem fancyhdr titlesec xcolor collection-fontsrecommended
```

**Compile the package:**

```bash
cd ~/repo/requirements
python3 scripts/build-package.py
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

### Linux / WSL (Ubuntu)

If `make pdf` fails with `/bin/sh: 1: pdflatex: not found`, your Ubuntu system
does not have the LaTeX compiler installed yet.

Install TeX Live with the packages our template requires:

```bash
sudo apt update
sudo apt install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended
```

Why these packages:

- `texlive-latex-base` provides `pdflatex`
- `texlive-latex-recommended` and `texlive-latex-extra` provide the LaTeX
  packages used by our template
- `texlive-fonts-recommended` provides the recommended fonts commonly expected
  by LaTeX documents

This is the Ubuntu install path students should use before running `make pdf`.
It covers the LaTeX packages used by the build output, including `longtable`,
`booktabs`, `hyperref`, `enumitem`, `fancyhdr`, `xcolor`, and `titlesec`.

**Compile the package:**

```bash
cd ~/repo/requirements
python3 scripts/build-package.py
pdflatex output/requirements-package.tex
pdflatex output/requirements-package.tex
```

---

## VS Code: LaTeX Workshop Extension

If you use VS Code, the **LaTeX Workshop** extension gives you auto-compile on
save and an inline PDF preview.

1. Install a LaTeX distribution first (MiKTeX, MacTeX, or TeX Live from above)
2. In VS Code, open Extensions (Ctrl+Shift+X) and search for "LaTeX Workshop"
3. Install the extension by James Yu
4. Open a `.tex` file — it compiles automatically when you save
5. The PDF preview opens in a side panel inside VS Code

This is optional but convenient if you want to inspect or tweak the LaTeX output
without leaving your editor.

---

## Using Make

The Makefile includes shortcuts for building:

```bash
make build        # generate .tex, .md, and .json outputs
make build-tex    # generate .tex output only
make pdf          # generate .tex and compile to PDF in one step
```

---

## Troubleshooting

**`pdflatex: command not found`**
Your LaTeX distribution is not installed or not on your PATH. On Windows, open a
new terminal after installing MiKTeX. On macOS with BasicTeX, restart your
terminal. On Ubuntu / WSL, install the required packages:

```bash
sudo apt update
sudo apt install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended
```

Then verify:

```bash
pdflatex --version
```

**Missing package error (`.sty` file not found)**
If using MiKTeX with auto-install enabled, it should download the package
automatically. If using TeX Live on Linux, install `texlive-latex-extra`:
```bash
sudo apt install texlive-latex-extra
```
On macOS BasicTeX:
```bash
sudo tlmgr install packagename
```

**Table of contents shows wrong page numbers**
Run `pdflatex` a second time. LaTeX needs two passes to resolve cross-references.

**PDF looks correct but you just want to share it**
Use [Overleaf](https://www.overleaf.com) — paste the `.tex` content, compile,
and download the PDF. No local install needed.
