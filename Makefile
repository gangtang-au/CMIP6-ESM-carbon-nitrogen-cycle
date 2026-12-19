# Run the notebooks in order (000 -> 003), saving each executed notebook in place.
# Usage: make env (create/update the conda environment) | make all (runs 000-003 in order) | make 000 | make 001 | make 002 | make 003 (each runs only that notebook)
#        make all OVERWRITE=1   regenerate existing outputs (default: skip them)
# Requires the cmip6cn conda environment: run `make env` once, then `conda activate cmip6cn`.
# Notebooks run from notebooks/, so paths such as Path.cwd().parent resolve correctly.

NB_DIR := notebooks
NB000 := 000_get_land_area_related.ipynb
NB001 := 001_process_to_annual_gridded.ipynb
NB002 := 002_process_to_annual_global_total.ipynb
NB003 := 003_plot_annual_global_total.ipynb

OVERWRITE ?= 0
export OVERWRITE

RUN = cd $(NB_DIR) && jupyter nbconvert --to notebook --execute --inplace \
	--ExecutePreprocessor.timeout=-1 $(1)

.PHONY: env all 000 001 002 003

env:
	conda env update -f environment.yml --prune

all: 000 001 002 003

000:
	$(call RUN,$(NB000))

001:
	$(call RUN,$(NB001))

002:
	$(call RUN,$(NB002))

003:
	$(call RUN,$(NB003))
