"""
Logger Module

This module handles logging of file integrity changes to a log file.
"""

import os
from datetime import datetime


def log_change(log_file_path, file_path, change_type):
    """
    Log a file integrity change to the log file.
    
    This function writes an entry to the log file with:
    - Timestamp of when the change was detected
    - File path
    - Type of change (Modified, Deleted, or New)
    
    Args:
        log_file_path (str): Path to the log file
        file_path (str): Path of the file that changed
        change_type (str): Type of change (MODIFIED, DELETED, or NEW)
    """
    # Get current date and time
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Format the log entry
    log_entry = f"[{timestamp}] {change_type}: {file_path}\n"
    
    # Open log file in append mode (add to end of file)
    # If file doesn't exist, it will be created
    with open(log_file_path, "a", encoding="utf-8") as log_file:
        log_file.write(log_entry)


def initialize_log(log_file_path):
    """
    Initialize the log file with a header.
    
    This function creates or clears the log file and writes a header.
    
    Args:
        log_file_path (str): Path to the log file
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    header = f"=== File Integrity Monitoring Log ===\n"
    header += f"Started: {timestamp}\n"
    header += f"{'=' * 50}\n\n"
    
    # Write mode creates new file or overwrites existing one
    with open(log_file_path, "w", encoding="utf-8") as log_file:
        log_file.write(header)
