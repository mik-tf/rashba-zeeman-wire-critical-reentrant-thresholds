PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := rashba-zeeman-wire-critical-reentrant-thresholds.pdf

.PHONY: all check figures pdf lean clean

all: check figures pdf

check: results/verify_analytic.txt results/verify_spectral_sweep.txt results/boundary_scan.txt

results/verify_analytic.txt: code/verify_analytic.py
	@mkdir -p results
	$(PYTHON) -I $< > $@

results/verify_spectral_sweep.txt: code/verify_spectral_sweep.py
	@mkdir -p results
	$(PYTHON) -I $< > $@

results/boundary_scan.txt: code/boundary_scan.py
	@mkdir -p results
	$(PYTHON) -I $< > $@

figures:
	$(PYTHON) -B figures/make_figures.py
	$(PYTHON) -B intro/figures/make_intro_figure.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md figures/fig1_critical_dispersion_and_scaling.pdf figures/fig2_reentrant_v3_brackets.pdf
	MDTEXPDF_TOOL_ONLY=1 $(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md intro/figures/fig1_wire_thresholds_intro.pdf
	cd intro && MDTEXPDF_TOOL_ONLY=1 $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake exe cache get && lake build

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
