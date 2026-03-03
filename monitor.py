"""
Monitor Module
Hash-Driven Integrity Validation Framework for File Tamper Detection
"""

import os
import json
import time
from datetime import datetime
from colorama import Fore
from hash_utils import calculate_file_hash, scan_directory
from logger import log_change, initialize_log


# ------------------------------------------------------------
# BASELINE CREATION
# ------------------------------------------------------------

def create_baseline(directory_path,
                    baseline_file="baseline.json",
                    hash_file="baseline.hash",
                    log_file="integrity_log.txt"):

    print(Fore.CYAN + "\n[ BASELINE CREATION ]")
    print(f"{'Directory':<25}: {directory_path}")
    print(f"{'Algorithm':<25}: SHA-256")
    print(f"{'Execution Time':<25}: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    initialize_log(log_file)

    file_paths = scan_directory(directory_path)

    if not file_paths:
        print(Fore.RED + "No files found in directory.")
        return {}

    total_data_size = 0
    baseline_hashes = {}
    start_time = time.time()

    for file_path in file_paths:
        file_hash = calculate_file_hash(file_path)

        if file_hash:
            size = os.path.getsize(file_path)
            total_data_size += size

            relative_path = os.path.relpath(file_path, directory_path)

            baseline_hashes[relative_path] = {
                "hash": file_hash,
                "file_size": size,
                "last_modified": datetime.fromtimestamp(
                    os.path.getmtime(file_path)
                ).strftime("%Y-%m-%d %H:%M:%S")
            }

    total_time = time.time() - start_time
    avg_time = total_time / len(baseline_hashes)

    baseline_data = {
        "algorithm": "sha256",
        "total_files": len(baseline_hashes),
        "files": baseline_hashes
    }

    with open(baseline_file, "w", encoding="utf-8") as f:
        json.dump(baseline_data, f, indent=2)

    baseline_hash = calculate_file_hash(baseline_file)

    with open(hash_file, "w") as f:
        f.write(baseline_hash)

    print(Fore.GREEN + "\nBaseline successfully created.")

    print(Fore.CYAN + "\n[ PERFORMANCE METRICS - BASELINE ]")
    print(f"{'Total Files Hashed':<30}: {len(baseline_hashes)}")
    print(f"{'Total Data Processed (MB)':<30}: {total_data_size / (1024*1024):.2f}")
    print(f"{'Total Time (sec)':<30}: {total_time:.6f}")
    print(f"{'Avg Time/File (ms)':<30}: {avg_time * 1000:.4f}")

    return baseline_hashes


# ------------------------------------------------------------
# VERIFY BASELINE INTEGRITY
# ------------------------------------------------------------

def verify_baseline_integrity(baseline_file="baseline.json",
                              hash_file="baseline.hash"):

    if not os.path.exists(baseline_file) or not os.path.exists(hash_file):
        return False

    current_hash = calculate_file_hash(baseline_file)

    with open(hash_file, "r") as f:
        stored_hash = f.read().strip()

    return current_hash == stored_hash


# ------------------------------------------------------------
# INTEGRITY CHECK
# ------------------------------------------------------------

def check_integrity(directory_path,
                    baseline_file="baseline.json",
                    hash_file="baseline.hash",
                    log_file="integrity_log.txt"):

    print(Fore.CYAN + "\n[ INTEGRITY CHECK ]")
    print(f"{'Directory':<25}: {directory_path}")
    print(f"{'Execution Time':<25}: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    if not verify_baseline_integrity(baseline_file, hash_file):
        print(Fore.RED + "CRITICAL: Baseline file tampered.")
        return

    if not os.path.exists(baseline_file):
        print(Fore.RED + "Baseline not found. Create baseline first.")
        return

    with open(baseline_file, "r", encoding="utf-8") as f:
        baseline = json.load(f)["files"]

    initialize_log(log_file)

    current_file_paths = scan_directory(directory_path)
    current_files = {
        os.path.relpath(path, directory_path): path
        for path in current_file_paths
    }

    modified = []
    deleted = []
    new = []

    total_data_size = 0
    start_time = time.time()

    for relative_path, data in baseline.items():

        if relative_path not in current_files:
            deleted.append(relative_path)
            log_change(log_file, relative_path, "DELETED")
        else:
            path = current_files[relative_path]
            total_data_size += os.path.getsize(path)

            current_hash = calculate_file_hash(path)

            if current_hash != data["hash"]:
                modified.append(relative_path)
                log_change(log_file, relative_path, "MODIFIED")

    for relative_path in current_files:
        if relative_path not in baseline:
            new.append(relative_path)
            log_change(log_file, relative_path, "NEW")

    total_time = time.time() - start_time
    avg_time = total_time / len(current_files) if current_files else 0

    print(Fore.CYAN + "\n[ VERIFICATION SUMMARY ]")
    print(f"{'Total Files Scanned':<30}: {len(current_files)}")
    print(f"{'Modified':<30}: {len(modified)}")
    print(f"{'Deleted':<30}: {len(deleted)}")
    print(f"{'New':<30}: {len(new)}")

    # Detailed file listing
    if modified:
        print("\nModified Files:")
        for file in modified:
            print(f" - {file}")

    if deleted:
        print("\nDeleted Files:")
        for file in deleted:
            print(f" - {file}")

    if new:
        print("\nNew Files:")
        for file in new:
            print(f" - {file}")

    print(Fore.CYAN + "\n[ PERFORMANCE METRICS - VERIFICATION ]")
    print(f"{'Total Data Processed (MB)':<30}: {total_data_size / (1024*1024):.2f}")
    print(f"{'Total Time (sec)':<30}: {total_time:.6f}")
    print(f"{'Avg Time/File (ms)':<30}: {avg_time * 1000:.4f}")

    if not modified and not deleted and not new:
        print(Fore.GREEN + "\nIntegrity Status       : SAFE")
    else:
        print(Fore.RED + "\nIntegrity Status       : COMPROMISED")