import os
import pandas as pd
import geopandas as gpd
import pyproj
import glob

# NOTE: This script might take a while to run and requires sufficient memory

#############################
### SPECIFY SUBSET REGION ###
#############################

# Set to False if you want only want to generate the full bedmap123 dataset without subsetting
SUBSET = True

# Replace with your desired region name and coordinates. The coordinates are in Antarctic Polar Stereographic (EPSG:3031) projection.

region_name = "gamburtsev" 

# This example covers a 300 x 300 km region over the Gambursev Mountains
region_x_min = 800_000
region_x_max = 1_100_000
region_y_min = 50_000
region_y_max = 350_000

#################################
### SPECIFY PATH TO DIRECTORY ###
################################# 

# CHANGE THIS TO YOUR PATH, same as in the step1 download script
path_to_bedmap_statsum_data_folder = "/Users/kim.bente/DATA/bedmap_statistically_summarised_data"

# paths to subfolders
# Subdirectories for different Bedmap versions
path_to_bedmap1_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap1_statsum_data")
path_to_bedmap2_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap2_statsum_data")
path_to_bedmap3_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap3_statsum_data")

# list all point shapefiles, at any depth
def find_point_shapefiles(folder):
    pattern = os.path.join(folder, "**", "*_points.shp")
    return sorted(glob.glob(pattern, recursive = True))

list_of_bedmap1_shp_files = find_point_shapefiles(path_to_bedmap1_statsum_data_folder)
list_of_bedmap2_shp_files = find_point_shapefiles(path_to_bedmap2_statsum_data_folder)
list_of_bedmap3_shp_files = find_point_shapefiles(path_to_bedmap3_statsum_data_folder)

##########################
### EXTRACT AND COMBINE ###
##########################

gdf_list = []

for version, shp_files in [
    ("bedmap1", list_of_bedmap1_shp_files),
    ("bedmap2", list_of_bedmap2_shp_files),
    ("bedmap3", list_of_bedmap3_shp_files),
]:
    print(f"\nFound {len(shp_files)} point shapefiles for {version}.")

    for shp_path in shp_files:
        print(f"Reading {os.path.basename(shp_path)} ...")
        gdf = gpd.read_file(shp_path)

        # Reproject to Antarctic Polar Stereographic
        gdf = gdf.to_crs("EPSG:3031")

        if gdf.empty:
            continue

        gdf["x"] = gdf.geometry.x
        gdf["y"] = gdf.geometry.y
        gdf["bedmap_version"] = version
        gdf["source_file"] = os.path.basename(shp_path)
        gdf_list.append(gdf)

    # End shp_files loop
    print(f"Finished processing {version}.")

# End version loop
if not gdf_list:
    raise ValueError("No points found. Check the folder paths.")

# contains points from bedmap1,2,3
combined_gdf = gpd.GeoDataFrame(
    pd.concat(gdf_list, ignore_index = True), geometry = "geometry", crs = "EPSG:3031"
)
print(f"\nCombined {len(combined_gdf):,} points.")
print(combined_gdf.columns.tolist())

# Save the combined data to a CSV file. This step takes a while, so be patient.
# NOTE: This will overwrite the file if it already exists
output_path = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap123_statsum.csv")
combined_gdf.drop(columns = "geometry").to_csv(output_path, index = False)

print(f"Combined dataset with all statistically summarised points saved to {output_path}.")

##################
### SUBSETTING ###
##################

if SUBSET:
    # Subset to the specified region
    combined_gdf_subset = combined_gdf[
        combined_gdf["x"].between(region_x_min, region_x_max) &
        combined_gdf["y"].between(region_y_min, region_y_max)
    ]

    output_path_subset = os.path.join(path_to_bedmap_statsum_data_folder, f"bedmap123_statsum_subset_{region_name}.csv")
    combined_gdf_subset.drop(columns = "geometry").to_csv(output_path_subset, index = False)
    print(f"Subset of {len(combined_gdf_subset):,} points for {region_name} saved to {output_path_subset}.")