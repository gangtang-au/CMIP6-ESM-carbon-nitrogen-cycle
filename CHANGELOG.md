# Changelog

## 2026-12-20 -- Rewrite processing pipeline

- Rewrote the data processing pipeline in the
  [GitHub repository](https://github.com/gangtang-au/CMIP6-ESM-carbon-nitrogen-cycle),
  including
  - Replaced `001_process_to_annual_data.ipynb`, `002_process_to_global_annual_data.ipynb`
    and `003_plot_global_annual_data.ipynb` with `001_process_to_annual_gridded.ipynb`,
    `002_process_to_annual_global_total.ipynb`, and `003_plot_annual_global_total.ipynb`.
    Essentially the same processing steps as in the previous version but with 
    improved modularity, better flexibility, and clearer documentation. We 
    identified two causes of the initial-year jumps in the previous data: (1) timestamps
    of variables from the same model–experiment–ensemble member combination could 
    differ, and (2) incomplete years containing only 11 months of data were included 
    in the annual integration. These issues resulted in a problematic time axis and 
    affected the subsequent annual and global integration. To address these issues, 
    we now check that each year contains exactly 12 months of data, with one record 
    per calendar month, and process each variable independently into annual gridded 
    data before combining all variables into a single dataset. The annual gridded 
    data differ from the previous version for a few model–experiment–ensemble member 
    combinations in 1850 or 2015. However, the annual global totals remain very 
    similar to those of the previous version because of the corrections we 
    previously applied. Although the differences are relatively minor, we recommend 
    that users use the new version of the dataset.
  - Added `notebooks/utils.py` with shared plotting and saving helpers.
  - Added `Makefile` to run notebooks in order (`make all`).
  - Added `CHANGELOG.md` to track changes and updates to the dataset and processing
    pipeline.
  - Updated `README.md` to reflect the new notebook names, pipeline structure, and output
    files.
- Replaced `annual_data.tar.gz` with `annual_gridded.tar.gz`. The new file reflects the
  updated processing pipeline. Similarly, because of the large file size and uploading
  difficulty in Zenodo, the file is provided in
  [Figshare](https://doi.org/10.26188/34089963.v2).
- Replaced `global_annual_data.tar.gz` with `annual_global_total.tar.gz`, within which we
  replaced `CMIP6_ESM_carbon_nitrogen_cycle_outputs_global_annual_processed_by_Gang_Tang.nc`
  with `CMIP6_ESM_carbon_nitrogen_cycle_outputs_annual_global_total.nc`. The new file
  reflects the updated processing pipeline.
- Replaced `carbon_nitrogen_key_fluxes.png`, `carbon_nitrogen_state_variables.png`, and
  `carbon_nitrogen_state_changes.png` with `annual_global_flux.png`,
  `annual_global_state.png`, and `annual_global_state_delta.png`. The rename
  considers that now the state and state delta plots also include `tas` in this version.

## 2026-11-19 -- Migrate notebooks to GitHub

- Moved the processing code, Jupyter notebooks, and environment configuration to the
  [GitHub repository](https://github.com/gangtang-au/CMIP6-ESM-carbon-nitrogen-cycle)
  for improved maintainability and reproducibility.
- Removed `notebooks.tar.gz`, `environment.yml`, and `README.ipynb` from the dataset, as
  their contents have been migrated to GitHub or replaced. Added `README.md` (see the
  [GitHub repository](https://github.com/gangtang-au/CMIP6-ESM-carbon-nitrogen-cycle))
  to replace `README.ipynb` and provide an overview of the dataset.
- Added `carbon_nitrogen_key_fluxes.png`, `carbon_nitrogen_state_variables.png`,
  and `carbon_nitrogen_state_changes.png` to illustrate the global land-integrated 
  carbon-nitrogen cycle data.

## 2026-10-27 -- Metadata correction

- Corrected the notebook used to generate `CMIP6_ESM_carbon_nitrogen_cycle_outputs_global_annual_processed_by_Gang_Tang.nc` 
  in `global_annual_data.tar.gz`, which previously did not save the intended notes as 
  dataset attributes.
- The dataset metadata has now been corrected, while the data values remain unchanged.

## 2026-10-08 -- Initial upload

- Added `README.ipynb`: A notebook documenting the background, data processing and
  correction procedures, and data distribution.
- Added `notebooks.tar.gz` and `environment.yml`: Source code and the environment file
  for reproducing the data processing workflow.
- Added `land_area_related.tar.gz`: Multiple `.pkl` files containing ESM-specific grid
  area, land fraction, and land area data.
- Added `global_annual_data.tar.gz`: A single NetCDF file, `CMIP6_ESM_carbon_nitrogen_cycle_outputs_global_annual_processed_by_Gang_Tang.nc`, containing global land-integrated annual data for all ESMs and experiments.
- Added `annual_data.tar.gz`: Multiple NetCDF files containing gridded annual data 
  for each model–experiment combination. This file is not provided here because of
  difficulties uploading the large global gridded annual data to Zenodo. Instead, it 
  is available from Figshare (link: https://doi.org/10.26188/34089963).