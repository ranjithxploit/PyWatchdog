import hashlib
import os
import json 
from pathlib import Path
import time

#function for calcculating the hash of file
def calc_hash(file_path):
    hash_obj = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except IOError:
        return None

#to create an json baseline of the files in the folder/diirectory
def create_baseline(directory, baseline_file):
    baseline = {}
    for root, _, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            file_hash = calc_hash(file_path)
            if file_hash:
                baseline[file_path] = file_hash
    with open(baseline_file, 'w') as f:
        json.dump(baseline, f, indent=4)
    print(f"Baseline created with {len(baseline)} files.")
    return baseline

#to monitor the changes in the files for every 10 seconds
def monitor_changes(directory, baseline_file, interval=10):
    if not os.path.exists(baseline_file):
        print("Baseline file not found. Please create a baseline first.")
        return

    with open(baseline_file, 'r') as f:
        baseline = json.load(f)

    while True:
        current_state = {}
        for root, _, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                file_hash = calc_hash(file_path)
                if file_hash:
                    current_state[file_path] = file_hash

        added = set(current_state.keys()) - set(baseline.keys())
        removed = set(baseline.keys()) - set(current_state.keys())
        modified = {file for file in current_state if file in baseline and current_state[file] != baseline[file]}

        if added or removed or modified:
            print("Changes detected:")
            if added:
                print(f"Added: {', '.join(added)}")
            if removed:
                print(f"Removed: {', '.join(removed)}")
            if modified:
                print(f"Modified: {', '.join(modified)}")
            baseline = current_state
            with open(baseline_file, 'w') as f:
                json.dump(baseline, f, indent=4)
        else:
            print("No changes detected.")

        time.sleep(interval)

#main function
if __name__ == "__main__":
    directory_to_monitor = " give the file path here (for hashing files and monitoring) "  # Change this to your target directory
    baseline_file = "baseline.json"
    
    if not os.path.exists(baseline_file):
        create_baseline(directory_to_monitor, baseline_file)
    
    monitor_changes(directory_to_monitor, baseline_file, interval=10)