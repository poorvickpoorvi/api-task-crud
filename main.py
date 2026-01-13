from drive_api import call_api
from config import BASE_URL, USER_ID

# --------------------------------
# STEP 1: GET ALL FOLDERS
# --------------------------------
print("\n--- FETCHING ALL FOLDERS ---")
call_api("GET", BASE_URL + "/folders")

# --------------------------------
# STEP 2: CREATE FOLDER (POST)
# --------------------------------
print("\n--- CREATING A NEW FOLDER ---")

create_body = {
    "title": "Interview-Test-Folder",
    "user_id": USER_ID,
    "order": 1
}

create_response = call_api(
    "POST",
    BASE_URL + "/folders",
    create_body
)

if create_response.status_code in [200, 201]:
    folder_id = create_response.json()["data"]["media_folder_id"]
    print("Created Folder ID:", folder_id)
else:
    print("Folder creation failed:", create_response.text)
    exit()

# --------------------------------
# STEP 3: RENAME FOLDER (PUT)
# --------------------------------
print("\n--- RENAMING FOLDER ---")

rename_body = {
    "title": "Interview-Test-Folder-Renamed",
    "user_id": USER_ID
}

rename_response = call_api(
    "PUT",
    BASE_URL + f"/folders/{folder_id}",
    rename_body
)

if rename_response.status_code == 200:
    print("Folder renamed successfully")
else:
    print("Rename failed:", rename_response.text)
    exit()

# --------------------------------
# STEP 4: DELETE FOLDER
# --------------------------------
print("\n--- DELETING FOLDER ---")

delete_response = call_api(
    "DELETE",
    BASE_URL + f"/folders/{folder_id}"
)

if delete_response.status_code == 200:
    print("Folder deleted successfully")
else:
    print("Delete failed:", delete_response.text)
