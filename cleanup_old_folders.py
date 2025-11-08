import os
import shutil

# ===============================
# Helper function to remove folders if empty or unnecessary
def remove_folder(folder_path):
    if os.path.exists(folder_path):
        if not os.listdir(folder_path):  # if empty
            shutil.rmtree(folder_path)
            print(f"🗑️ Removed empty folder: {folder_path}")
        else:
            print(f"⚠️ Folder not empty, please check manually: {folder_path}")
    else:
        print(f"❌ Folder not found: {folder_path}")

# ===============================
# CEW Dataset old folders
cew_base = r"dataset/cew/train_dataset"

old_cew_folders = [
    "openLeftEyes",
    "openRightEyes",
    "closedLeftEyes",
    "closedRightEyes"
]

for folder in old_cew_folders:
    remove_folder(os.path.join(cew_base, folder))

# ===============================
# YawDD old folders
yawdd_base = r"dataset/yawdd_frames"

old_yawdd_folders = [
    "normal",
    "yawn"
]

for folder in old_yawdd_folders:
    remove_folder(os.path.join(yawdd_base, folder))

print("\n✅ Cleanup complete. Only 'OpenEyes' and 'ClosedEyes' should remain now.")
