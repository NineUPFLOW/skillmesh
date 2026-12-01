---
name: pdflatex
description: Install and use pdflatex to compile LaTeX documents into PDFs on Linux. Use when generating academic papers, research publications, or any documents written in LaTeX.
license: MIT
triggers: [pdflatex]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/pdflatex/SKILL.md
  source_commit: 8a97e9b908611c9f79ff150ff5ff7a3951602908
  source_url: "https://github.com/OpenHands/extensions/tree/8a97e9b908611c9f79ff150ff5ff7a3951602908/skills/pdflatex"
  upstream_name: pdflatex
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-01T11:24:51Z"
  upstream_tags: pdflatex
---

PdfLatex is a tool that converts Latex sources into PDF. This is specifically very important for researchers, as they use it to publish their findings. It could be installed very easily using Linux terminal, though this seems an annoying task on Windows. Installation commands are given below.

* Install the TexLive base

```
apt-get install texlive-latex-base
```

On Windows, install MiKTeX or TeX Live with the native installer or a package manager such as `winget`. The `apt-get` commands only work in Linux or WSL.

* Also install the recommended and extra fonts to avoid running into errors, when trying to use pdflatex on latex files with more fonts.

```
apt-get install texlive-fonts-recommended
apt-get install texlive-fonts-extra
```

* Install the extra packages,

```
apt-get install texlive-latex-extra
```

Once installed as above, you may be able to create PDF files from latex sources using PdfLatex as below.
```
pdflatex latex_source_name.tex
```

Ref: http://kkpradeeban.blogspot.com/2014/04/installing-latexpdflatex-on-ubuntu.html
