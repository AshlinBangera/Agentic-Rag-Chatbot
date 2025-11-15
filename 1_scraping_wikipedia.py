#################################################################################################################################################################
###############################   1.  IMPORTING MODULES AND INITIALIZING VARIABLES   ############################################################################
#################################################################################################################################################################

from dotenv import load_dotenv
import os
import requests
import json
import pandas as pd
import glob

pd.options.mode.chained_assignment = None

load_dotenv()

###############################   HEADERS (DON'T CHANGE)   #######################################################################################################
headers = {
    'Authorization': 'Bearer '+os.getenv('BRIGHTDATA_API_KEY'),
    'Content-Type': 'application/json',
}

headers_status = {
    'Authorization': 'Bearer '+os.getenv('BRIGHTDATA_API_KEY'),
}

keywords = pd.read_excel("keywords.xlsx")

#################################################################################################################################################################
###############################   2.  IF SnapshotID IS NOT SET IN .XLSX FILE, TRIGGER CREATION OF THE SNAPSHOT   ################################################
#################################################################################################################################################################

ffile_exists = os.path.isfile(os.getenv("SNAPSHOT_STORAGE_FILE"))

# We will always just scrape fresh and write to datasets/data.txt
# (Ignore snapshot logic for now – Bright Data is returning NDJSON directly)

# 1) Build the input payload from keywords.xlsx
json_data = {
    "input": []
}

for ind in keywords.index:
    json_data["input"].append({
        "keyword": keywords.loc[ind, "Keyword"],
        "pages_load": int(keywords.loc[ind, "Pages"]),
    })

# 2) Params taken from your curl command
params = {
    "dataset_id": "gd_lr9978962kkjr3nx49",
    "notify": "false",
    "include_errors": "true",
    "type": "discover_new",
    "discover_by": "keyword",
}

# 3) Call the Bright Data scrape endpoint
response = requests.post(
    "https://api.brightdata.com/datasets/v3/scrape",
    params=params,
    headers=headers,
    json=json_data,
)

print("Status code:", response.status_code)
print("Response body (first 400 chars):")
print(response.text[:400])

if response.status_code != 200:
    raise SystemExit("BrightData scrape failed. Check API key / dataset_id / account status.")

# 4) Make sure dataset folder exists
dataset_folder = os.getenv("DATASET_STORAGE_FOLDER")
if not os.path.exists(dataset_folder):
    os.makedirs(dataset_folder)

# 5) Save the raw NDJSON/JSON lines to data.txt
with open(os.path.join(dataset_folder, "data.txt"), "w", encoding="utf-8") as f:
    f.write(response.text)

print("✅ Data saved to", os.path.join(dataset_folder, "data.txt"))