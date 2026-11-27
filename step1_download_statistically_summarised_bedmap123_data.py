import os
import subprocess
import shutil

##########################
### SPECIFY DOWNLOADER ###
##########################

# Options: "wget" or "curl"
# maxOS and Windows usually has curl pre-installed, while Linux usually has wget pre-installed.
downloader = "wget" 

#################################
### SPECIFY PATH TO DIRECTORY ###
################################# 

# WARNING: This script will create new directories and download large amounts of data
# CHANGE THIS AS NEEDED, specifiying your (full) local path to an empty data folder or a (not yet existing) folder that you want to download the data into. The following is an example:
path_to_bedmap_statsum_data_folder = "/Users/kim.bente/DATA/bedmap_statistically_summarised_data"

# Subdirectories for different Bedmap versions
path_to_bedmap1_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap1_statsum_data")
path_to_bedmap2_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap2_statsum_data")
path_to_bedmap3_statsum_data_folder = os.path.join(path_to_bedmap_statsum_data_folder, "bedmap3_statsum_data")

# Create all required directories
for folder in [
    path_to_bedmap_statsum_data_folder,
    path_to_bedmap1_statsum_data_folder,
    path_to_bedmap2_statsum_data_folder,
    path_to_bedmap3_statsum_data_folder
]:
    os.makedirs(folder, exist_ok = True)
    print(f"Created directory: {folder}")


## --- Bedmap1: Download shapefile folder, unzip, cleanup ---
path_to_bedmap1_shp_folder = os.path.join(path_to_bedmap1_statsum_data_folder, "BEDMAP1_1966-2000_AIR_BM1")
path_to_bedmap1_zip = path_to_bedmap1_shp_folder + ".zip"
bedmap1_statsum_url = (
    "https://ramadda.data.bas.ac.uk/repository/entry/show?"
    "entryid=925ac4ec-2a9d-461a-bfaa-6314eb0888c8&output=zip.tree"
)
print(f"\nDownloading Bedmap1 statistically summarised shapefiles ZIP to {path_to_bedmap1_zip} ...")
if downloader == "wget":
    subprocess.run(["wget", "-O", path_to_bedmap1_zip, bedmap1_statsum_url], check = True)
elif downloader == "curl":
    subprocess.run(["curl", "-L", "--fail", "-o", path_to_bedmap1_zip, bedmap1_statsum_url], check = True)
else:
    raise ValueError(f"Unknown downloader: {downloader}")
print("Bedmap1 shapefile ZIP download complete.")

print(f"\nExtracting Bedmap1 shapefiles into {path_to_bedmap1_shp_folder} ...")
subprocess.run(["unzip", "-o", "-j", path_to_bedmap1_zip, "-d", path_to_bedmap1_shp_folder], check = True)

# Remove the ZIP file
os.remove(path_to_bedmap1_zip)
print("Removed Bedmap1 shapefile ZIP.")

print("Bedmap1 download of statistically summarised shapefiles complete.")


# --- Bedmap2: Download shapefile folders, unzip, move, cleanup ---
path_to_bedmap2_zip = os.path.join(path_to_bedmap2_statsum_data_folder, "bedmap2_statsum.zip")
bedmap2_statsum_url = (
    "https://ramadda.data.bas.ac.uk/repository/entry/show?"
    "entryid=0f90d926-99ce-43c9-b536-0c7791d1728b&output=zip.tree"
)
print(f"\nDownloading Bedmap2 statistically summarised shapefiles ZIP to {path_to_bedmap2_zip} ...")
if downloader == "wget":
    subprocess.run(["wget", "-O", path_to_bedmap2_zip, bedmap2_statsum_url], check = True)
elif downloader == "curl":
    subprocess.run(["curl", "-L", "--fail", "-o", path_to_bedmap2_zip, bedmap2_statsum_url], check = True)
else:
    raise ValueError(f"Unknown downloader: {downloader}")
print("Bedmap2 shapefile ZIP download complete.")

bedmap2_extract_folder = os.path.join(path_to_bedmap2_statsum_data_folder, "_extracted")
print(f"\nExtracting Bedmap2 shapefile ZIP into {bedmap2_extract_folder} ...")
subprocess.run(["unzip", "-o", path_to_bedmap2_zip, "-d", bedmap2_extract_folder], check = True)

# Remove the ZIP file
os.remove(path_to_bedmap2_zip)
print("Removed Bedmap2 shapefile ZIP.")

# Move subfolders from the outer wrapper folder to the main Bedmap2 folder
contents = os.listdir(bedmap2_extract_folder)
bedmap2_nested = bedmap2_extract_folder
if len(contents) == 1 and os.path.isdir(os.path.join(bedmap2_extract_folder, contents[0])):
    bedmap2_nested = os.path.join(bedmap2_extract_folder, contents[0])

for name in os.listdir(bedmap2_nested):
    shutil.move(os.path.join(bedmap2_nested, name), path_to_bedmap2_statsum_data_folder)
shutil.rmtree(bedmap2_extract_folder)
print("Moved Bedmap2 subfolders and cleaned up nested folder.")

print("Bedmap2 download of statistically summarised shapefiles complete.")


# --- Bedmap3: Download shapefile folders, unzip, move, cleanup ---
path_to_bedmap3_zip = os.path.join(path_to_bedmap3_statsum_data_folder, "bedmap3_statsum.zip")
bedmap3_statsum_url = (
    "https://ramadda.data.bas.ac.uk/repository/entry/show?"
    "entryid=a72a50c6-a829-4e12-9f9a-5a683a1acc4a&output=zip.tree"
)
print(f"\nDownloading Bedmap3 statistically summarised shapefiles ZIP to {path_to_bedmap3_zip} ...")
if downloader == "wget":
    subprocess.run(["wget", "-O", path_to_bedmap3_zip, bedmap3_statsum_url], check = True)
elif downloader == "curl":
    subprocess.run(["curl", "-L", "--fail", "-o", path_to_bedmap3_zip, bedmap3_statsum_url], check = True)
else:
    raise ValueError(f"Unknown downloader: {downloader}")
print("Bedmap3 shapefile ZIP download complete.")

bedmap3_extract_folder = os.path.join(path_to_bedmap3_statsum_data_folder, "_extracted")
print(f"\nExtracting Bedmap3 shapefile ZIP into {bedmap3_extract_folder} ...")
subprocess.run(["unzip", "-o", path_to_bedmap3_zip, "-d", bedmap3_extract_folder], check = True)

# Remove the ZIP file
os.remove(path_to_bedmap3_zip)
print("Removed Bedmap3 shapefile ZIP.")

# Move subfolders from the outer wrapper folder to the main Bedmap3 folder
contents = os.listdir(bedmap3_extract_folder)
bedmap3_statsum_nested = bedmap3_extract_folder
if len(contents) == 1 and os.path.isdir(os.path.join(bedmap3_extract_folder, contents[0])):
    bedmap3_statsum_nested = os.path.join(bedmap3_extract_folder, contents[0])

for name in os.listdir(bedmap3_statsum_nested):
    shutil.move(os.path.join(bedmap3_statsum_nested, name), path_to_bedmap3_statsum_data_folder)
shutil.rmtree(bedmap3_extract_folder)
print("Moved Bedmap3 subfolders and cleaned up nested folder.")

print("Bedmap3 download of statistically summarised shapefiles complete.")