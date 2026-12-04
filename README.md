# Downloading and processing Bedmap point data (Bedmap 1, 2 and 3)

This repository contains two independent Python pipelines for downloading, combining, and processing Antarctic bed elevation and ice thickness observations from the cumulative Bedmap data compilation. These datasets are described in [Fremand et al. 2023](https://essd.copernicus.org/articles/15/2695/2023/) and used in [Pritchard et al. 2025](https://www.nature.com/articles/s41597-025-04672-y) to generate Bedmap3, the gridded Antarctic bed topography product.

**Pipeline A** downloads and processes all individual, standardised data points, while **pipeline B** downloads and processes the statistically summerised data points (summerised to a 500 m grid).

| | A. Individual data points | B. Statistically summarised data points |
|---|---|---|
| What one row is | A survey measurement point | A summary of the points within a 500 x 500 m grid cell |
| Source format | CSV | Shapefile / GeoPackage |
| Use it when | You need along-track detail and full information | You want to reduce uneven sampling density and deal with a smaller dataset|

# PIPELINE A - Download and process individual (unaggregated) data points

### Inputs
- 151 standardised (but relatively raw) .csv files, one per survey data set, from the Bedmap1, Bedmap2 and Bedmap3 collections, which together cover all surveys that are included in the cumulative Bedmap compilation over Antarctica (see https://www.bas.ac.uk/project/bedmap/).

### Outputs
- `bedmap123.csv` a single .csv file that combines all these individual survey data sets into one and applies basic consistency checks.
- `bedmap123_metadata.csv` the corresponding meta data set. 
- `bedmap123_subset_{region}.csv` a subset of `bedmap123.csv` for a smaller rectangular region, defined by it's Antarctic Polar Stereographic corner coordinates. 

## Step 0 - create environment

- `conda env create -f environment.yml`
- `conda activate preprocess_bedmap_env`

### Step 1 - Download Bedmap
- In `step1_download_individual_data_points_bedmap123.py` replace `path_to_bedmap_data_folder` with your own local path. Run the python script with `python step1_download_individual_data_points_bedmap123.py` from the terminal. This will automatically download, unzip, and organise all **Bedmap** data files. Specify the downloader (wget or curl) based on your operating system. The script has only been tested on os. If you have trouble with this script or you are not on os, also see this [BAS resource from the Geophyscis Book by the UK Polar Centre](https://antarctica.github.io/PDC_GeophysicsBook/BEDMAP/Downloading_the_Bedmap_data.html) for useful information.
- $\color{red}{\textsf{WARNING:}}$ This script downloads 11 GB of data!
    - Bedmap1: 0.157 GB  
    - Bedmap2: 3.2 GB  
    - Bedmap3: 6.8 GB  
- All standardised .csv files from the Bedmap1, Bedmap2 and Bedmap3 collections are downloaded from the [UK Polar Data Centre](https://www.bas.ac.uk/data/uk-pdc/). The lists of .csv files are visible on [this Bristish Antarctic Survey (BAS) webpage](https://www.bas.ac.uk/project/bedmap/#data).
- Also check out this [Github repository](https://github.com/kimbente/bedmap) for some additional analysis of Bedmap123 data.

### Step 2 - Process Bedmap (combine, clean, subset region)

- In `step2_process_individual_data_points_bedmap123.py`, specify your preference about which variable you care about (i.e. ice thickness or bed elevation) by setting bool_remove_rows_without_ice_thickness and/or bool_remove_rows_without_bed_elevation. Also make sure you set `path_to_bedmap_data_folder` to the same path you used for the download script in Step 1. Here, we set `bool_remove_rows_without_ice_thickness = True` because we will be using ice thickness measurements.
    - For only `bool_remove_rows_without_ice_thickness = True` the resulting data set contains ~ 82 M points (i.e. rows.) and is 9.5 GB large.
    - For only `bool_remove_rows_without_bed_elevation = True` the resulting data set contains ~ 67 M points (i.e. rows.)
- Run the script with `python step2_process_individual_data_points_bedmap123.py` from the terminal.
- The script combines all csv files into a standardised pd.Dataframe (pandas) and performs a set of cleaning and processing steps.
- Number of csv files to combine: 151 
    - Number of bedmap1 csv files: 1
    - Number of bedmap2 csv files: 66
    - Number of bedmap3 csv files: 84
- Next - if toggled on - the data is subsetted for a region. As an example we create a subset for the Byrd catchment regions. The subset of data for this 300 x 300 km region is more managable in size and only contains 750k data points, reducing the file size to 0.085 GB. Antarctic Polar Stereographic boundry coordinates (see [EPSG:3031](https://epsg.io/3031)) are used to subset the data. For a user-friendly, non-programmatic conversion between regular geographic coordinates and Polar Stereographic coordinates we recommend [this conversion webtool by the Polar Geospatial Center (University of Minnesota)](https://www.pgc.umn.edu/apps/convert/).

## List of files with brief explanantions

- [step1_download_individual_data_points_bedmap123.py](step1_download_individual_data_points_bedmap123.py) downloads all standardised raw data from Bedmap1, Bedmap2, and Bedmap3.
- [step2_process_individual_data_points_bedmap123.py](step2_process_individual_data_points_bedmap123.py) processes and cleans the downloaded raw datasets to then generate one pd.Dataframe.

# PIPELINE B - Download and process statistically summarised data points

### Inputs
- 156 shapefiles (sets of .cpg, .dbf, .gpkg, .prj, .shp, and .shx file), one per survey data set, for Bedmap1, Bedmap2 and Bedmap3.

### Outputs
- `bedmap123_statsum.csv` a single .csv file that combines all shapefiles into one.
- `bedmap123_statsum_subset_{region_name}.csv` a subset of`bedmap123_statsum.csv` for a smaller rectangular region, defined by it's Antarctic Polar Stereographic corner coordinates.

## Step 0 - create environment

- `conda env create -f environment.yml`
- `conda activate preprocess_bedmap_env`

### Step 1 - Download Bedmap shapefiles
- In `step1_download_statistically_summarised_data_bedmap123.py` replace `path_to_bedmap_statsum_data_folder` with your own local path. Run the python script with `python step1_download_statistically_summarised_data_bedmap123.py` from the terminal. This will automatically download and organise all **Bedmap** data files. Specify the downloader (wget or curl) based on your operating system. The script has only been tested on os. 
- $\color{red}{\textsf{WARNING:}}$ This script downloads 4.6 GB of data!
    - Bedmap1: 0.32 GB  
    - Bedmap2: 1.93 GB  
    - Bedmap3: 2.32 GB  
- All geospatial vector files (shapefile set and GeoPackage) from the Bedmap1, Bedmap2 and Bedmap3 collections are downloaded from the [UK Polar Data Centre](https://www.bas.ac.uk/data/uk-pdc/). The lists of folders and files are visible on [this Bristish Antarctic Survey (BAS) webpage](https://www.bas.ac.uk/project/bedmap/#data).

### Step 2 - Process Bedmap (combine and subset region)

- In `step2_process_statistically_summarised_data_bedmap123.py`, make sure you set `path_to_bedmap_data_folder` to the same path you used for the download script in step 1.
- Run the script with `python step2_process_statistically_summarised_data_bedmap123.py` from the terminal.
- The script combines all shapefiles into a standardised pd.Dataframe (pandas).
- Number of csv files to combine: 156 
    - Number of bedmap1 shapefile sets: 1
    - Number of bedmap2 shapefile sets: 67
    - Number of bedmap3 shapefile sets: 88
- Next - if toggled on - the data is subsetted for a region. As an example we create a subset for the Byrd catchment regions. The subset of data for this 300 x 300 km region is more managable in size and only contains 750k data points, reducing the file size to 0.085 GB. Antarctic Polar Stereographic boundry coordinates (see [EPSG:3031](https://epsg.io/3031)) are used to subset the data. For a user-friendly, non-programmatic conversion between regular geographic coordinates and Polar Stereographic coordinates we recommend [this conversion webtool by the Polar Geospatial Center (University of Minnesota)](https://www.pgc.umn.edu/apps/convert/).

## Links to research projects that use these pipelines

- [https://github.com/kimbente/FluxNet](https://github.com/kimbente/FluxNet): **Deep Learning Ice Shelf Basal Melt Rates via Differentiable Physics** (Kim Bente, Roman Marchant, Fabio Ramos), accepted at Climate Informatics 2026 and EDS.
- [https://github.com/kimbente/mass_conservation_on_rails](https://github.com/kimbente/mass_conservation_on_rails): **Mass Conservation on Rails - Rethinking Physics-Informed Learning of Ice Flow Vector Fields** (Kim Bente, Roman Marchant, Fabio Ramos), accepted at the NeurIPS 2025 Workshop on Tackling Climate Change with Machine Learning.
- [https://github.com/kimbente/dfNGP](https://github.com/kimbente/dfNGP): **Frozen Constraints, Fluid Uncertainty: Physics-Informed Probabilistic Modelling of Mass-Conserving Flow Fields for Environmental Applications** (Kim Bente, Roman Marchant, Fabio Ramos), under review.
- [https://github.com/kimbente/BO4AIS](https://github.com/kimbente/BO4AIS): **Bayesian Optimisation (BO) for the Antarctic Ice Sheet (AIS)**, accepted at the EGU 2026 Machine Learning for Cryospheric Sciences session.

# Bedmap3 references:
- *Pritchard, Hamish D., et al. "Bedmap3 updated ice bed, surface and thickness gridded datasets for Antarctica." Scientific data 12.1 (2025): 414.*
- *Frémand, Alice C., et al. "Antarctic Bedmap data: Findable, Accessible, Interoperable, and Reusable (FAIR) sharing of 60 years of ice bed, surface, and thickness data." Earth System Science Data 15.7 (2023): 2695-2710.*

# Contact

For any comments, questions or otherwise, please contact kim.bente@utas.edu.au

# Timestamp

This processing pipeline was last updated on *4 December 2026*.

# Annotated Screenshots

Location of input data files for both pipelines on Bedmap website

![screenshots/bedmap_website_annotated_screenshot.png](screenshots/bedmap_website_annotated_screenshot.png)

# ToDo
- create new version on zenodo