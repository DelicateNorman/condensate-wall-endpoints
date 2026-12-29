# Two ends of a binary condensate interface

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal proposer contributions, including equal supervision and computing resources.

[16-page note](proof.pdf) · [Text](proof.md) · [Finite-box output](sample.txt) · [Research excerpts](development.jsonl)

Does the strong-segregation energy have a universal positive endpoint coefficient at order K to the power −2/3? We work at fixed chemical potentials in a rectangular hard box with species exchange under reflection. Energies in the question refer to one half of the box. The note gives two earlier terms and a one-sided remainder estimate for review; the endpoint limit is not established.

## One-dimensional certificate

Run from this directory with Python 3.12.3 and assertions enabled.

~~~sh
python -m pip install python-flint==0.9.0
python layer.py
python negative.py
~~~

[layer.py](layer.py) checks [layer.json](layer.json) by Taylor integration in balls. An optional path can specify alternative decimal strings for lo and hi (the two trial slopes at initial amplitudes one) and claim (lower and upper bounds for the intercept **after** normalization to unit slope). The integration length and order are fixed. Section 13 proves that the two exits and the tail estimate suffice. [negative.py](negative.py) rejects seven invalid brackets or normalizations.

## Floating diagnostics

~~~sh
python -m pip install numpy==2.5.5 scipy==1.18.1
OPENBLAS_NUM_THREADS=1 python profile1d.py
OPENBLAS_NUM_THREADS=1 python box.py
OPENBLAS_NUM_THREADS=1 python corner.py
~~~

- [profile1d.py](profile1d.py) independently solves boundary value problems and computes the action by quadrature.
- [box.py](box.py) evaluates a stationary branch with extra midheight symmetry. In the sample, quadratic means the energy after subtracting the baseline and linear term, divided by delta squared. Scaled is the quotient on page 2. This script can take a few minutes. Tiny signed numerical tails, cancellation and mesh dependence are discussed on page 14.
- [corner.py](corner.py) explores a local square with artificial outer boundary conditions. These diagnostics do not certify any minimum or the limiting law.

Rebuild using Pandoc, pdfLaTeX, New TX, Source Sans Pro:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature search, derivation, programming, verification and writing. The tool excerpts are selected records.
