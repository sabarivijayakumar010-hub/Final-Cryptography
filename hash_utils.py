"""
Hash Utilities Module

This module provides functions for calculating SHA-256 hashes of files.
SHA-256 is a cryptographic hash function that produces a unique 256-bit hash value.
"""

import hashlib
import os


def calculate_file_hash(file_path):
    """
    Calculate the SHA-256 hash of a file.
    
    This function reads a file in chunks (to handle large files efficiently)
    and calculates its SHA-256 hash value.
    
    Args:
        file_path (str): The full path to the file
        
    Returns:
        str: The hexadecimal representation of the SHA-256 hash
    """
    # Create a SHA-256 hash object
    sha256_hash = hashlib.sha256()
    
    try:
        # Open the file in binary mode (read bytes, not text)
        with open(file_path, "rb") as file:
            # Read file in chunks of 8192 bytes (8KB) to handle large files
            # This prevents loading entire file into memory
            while True:
                chunk = file.read(8192)
                if not chunk:  # If no more data to read
                    break
                # Update the hash with the chunk of data
                sha256_hash.update(chunk)
        
        # Return the hexadecimal representation of the hash
        return sha256_hash.hexdigest()
    
    except IOError as e:
        # If file cannot be read, return None
        print(f"Error reading file {file_path}: {e}")
        return None


def scan_directory(directory_path):
    """
    Scan a directory and get all file paths.
    
    This function walks through all files in a directory (including subdirectories)
    and returns a list of all file paths.
    
    Args:
        directory_path (str): The path to the directory to scan
        
    Returns:
        list: A list of full file paths
    """
    file_paths = []
    
    # Check if directory exists
    if not os.path.exists(directory_path):
        print(f"Directory {directory_path} does not exist!")
        return file_paths
    
    # Walk through directory and all subdirectories
    # os.walk() returns (directory_path, subdirectories, files) for each directory
    for root, directories, files in os.walk(directory_path):
        for file_name in files:
            # Join directory path with file name to get full path
            full_path = os.path.join(root, file_name)
            file_paths.append(full_path)
    
    return file_paths
