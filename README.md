# What can a circular cascade resolve?

[Question and analysis](proof.pdf) · [text](proof.md) · [sources and checks](log.md)

Can the ambiguity of the radial charge profile always be bounded by a constant times log log(1/error) divided by log(1/error) from the circular-state transition energies? The charge and rms radius are fixed. Page 2 defines the exact nonrelativistic problem and the pairwise error convention.

For review: the data determine the profile at zero error. We give a lower bound of the proposed order, a weaker upper bound with exponent 2/3 and matching rates for an auxiliary moment model. We also supply a finite example of a hidden displacement exceeding 4.07% of the support radius at line tolerance 1e-9. This is not a claim about a particular isotope.

## Verify the finite example

Tested with Python 3.12.3. The arguments are certificate file, maximum allowed difference per line and minimum transport distance. The [checker](check.py) uses exact rational arithmetic; decimal printouts are for orientation.

```sh
python -m pip install python-flint==0.9.0
python check.py shells.json 8.075e-10 0.04072
python audit.py
```

Expected: PASS, then six exact interval matches and six rejected tests. [Independent audit](audit.py) uses standard-library fractions and a different polynomial basis. It checks both endpoints of all intervals in [shells.json](shells.json).

For another example use a JSON array of two records. All numerical inputs are strings representing fractions or finite decimals.

- weights: six nonnegative masses at radii 0, 1/5, ..., 1. The sum is one and the second moment is 3/5.
- levels: nonempty common-length prefix, in order starting at n=1. Each level is a list of increasing rows [radius, f, first derivative, second derivative] for the factor in u=r^n f. Start at zero, split at every shell within the trial range, end with three zero data. A common scale for each trial cancels. See pages 23–25.

The certificate tests a lower bound at one tolerance. It cannot by itself settle the rate. Rejection does not certify the opposite inequality.

## Additional controls and search

```sh
python -m pip install sympy==1.14.0 mpmath==1.3.0
python controls.py
```

[Controls](controls.py) test two Coulomb states, the shell integral, filter orders and four direct core quadratures. The optional numerical search [make.py](make.py) uses NumPy 2.5.5 and SciPy 1.18.1. Run it in a separate directory; it writes shells.json and is not needed to verify the pinned certificate. Numerical search details may vary with platform.

[65 selected development records](development.jsonl) include literature checks, technical drafts, progress updates and test results. They are excerpts, not a full transcript. Use the final files for reproduction. Rebuild the PDF using [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
