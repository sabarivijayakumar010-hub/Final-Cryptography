# File Integrity Monitoring System

A beginner-friendly Python project that monitors file integrity using SHA-256 cryptographic hashing.

## Project Overview

This system helps you detect unauthorized changes to files in a directory by:
1. Creating a baseline (snapshot) of file hashes
2. Periodically checking files against the baseline
3. Detecting modified, deleted, or newly added files
4. Logging all changes with timestamps

## Project Structure

```
file_integrity_monitor/
├── main.py              # Entry point - user interface
├── hash_utils.py        # SHA-256 hash calculation functions
├── monitor.py           # Baseline creation and integrity checking
├── logger.py            # Logging functionality
├── baseline.json        # Generated file - stores file hashes
└── integrity_log.txt    # Generated file - logs all changes
```

## Installation

No installation required! This project uses only Python standard libraries:
- `hashlib` - for SHA-256 hashing
- `os` - for file system operations
- `json` - for storing baseline data
- `datetime` - for timestamps

**Requirements:** Python 3.6 or higher

## How to Run

1. Navigate to the project directory:
   ```bash
   cd file_integrity_monitor
   ```

2. Run the main program:
   ```bash
   python main.py
   ```

3. Follow the menu prompts:
   - **Option 1**: Create Baseline (do this first!)
   - **Option 2**: Check Integrity (compare current files with baseline)
   - **Option 3**: Exit

## Usage Example

### Step 1: Create Baseline
```
Select option 1
Enter directory path: C:\MyDocuments\ImportantFiles
```
This creates `baseline.json` with SHA-256 hashes of all files.

### Step 2: Check Integrity
```
Select option 2
Enter directory path: C:\MyDocuments\ImportantFiles
```
This compares current files with the baseline and reports any changes.

## File Explanations

### 1. `hash_utils.py`

**Purpose:** Handles all hash-related operations.

**Functions:**
- `calculate_file_hash(file_path)`: Reads a file and calculates its SHA-256 hash
  - Reads file in chunks (8KB) to handle large files efficiently
  - Returns hexadecimal hash string (64 characters)
  
- `scan_directory(directory_path)`: Finds all files in a directory
  - Recursively walks through all subdirectories
  - Returns list of all file paths

**Why it's separate:** Keeps hash calculation logic isolated, making it easy to test and reuse.

---

### 2. `logger.py`

**Purpose:** Handles all logging operations.

**Functions:**
- `initialize_log(log_file_path)`: Creates/clears log file with header
  - Writes timestamp when monitoring starts
  
- `log_change(log_file_path, file_path, change_type)`: Logs a detected change
  - Records: timestamp, file path, change type (MODIFIED/DELETED/NEW)
  - Appends to log file (doesn't overwrite)

**Why it's separate:** Separates logging concerns from business logic, making it easy to modify logging format later.

---

### 3. `monitor.py`

**Purpose:** Core functionality - baseline creation and integrity checking.

**Functions:**
- `create_baseline(directory_path, baseline_file, log_file)`:
  1. Scans all files in directory
  2. Calculates SHA-256 hash for each file
  3. Saves hashes to `baseline.json` (JSON format)
  4. Returns dictionary of file paths and hashes

- `load_baseline(baseline_file)`: Reads baseline from JSON file
  - Returns dictionary of file paths and hashes
  - Returns empty dict if file doesn't exist

- `check_integrity(directory_path, baseline_file, log_file)`:
  1. Loads baseline from JSON
  2. Scans current files and calculates hashes
  3. Compares current hashes with baseline:
     - **Modified**: File exists but hash changed
     - **Deleted**: File in baseline but not found now
     - **New**: File found but not in baseline
  4. Logs all changes
  5. Prints summary report

**Why it's separate:** Contains the main business logic, making it easy to understand the monitoring workflow.

---

### 4. `main.py`

**Purpose:** User interface and program entry point.

**Functions:**
- `display_menu()`: Shows menu options to user
- `get_directory_path()`: Gets and validates directory path from user
- `main()`: Main program loop
  - Shows menu
  - Gets user choice
  - Calls appropriate functions
  - Repeats until user exits

**Why it's separate:** Separates user interface from business logic, making it easy to change the UI without affecting core functionality.

---

## System Flow Explanation

### Flow Diagram (Text-based)

```
┌─────────────────┐
│  Program Start  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Display Menu   │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌────────┐
│Option 1│ │Option 2│
│Baseline│ │Check   │
└───┬────┘ └───┬────┘
    │          │
    ▼          ▼
┌─────────────────────┐
│ Get Directory Path  │
└──────────┬──────────┘
           │
    ┌──────┴──────┐
    │             │
    ▼             ▼
┌─────────────┐ ┌──────────────────┐
│ CREATE      │ │ CHECK            │
│ BASELINE    │ │ INTEGRITY        │
└──────┬──────┘ └────────┬─────────┘
       │                 │
       ▼                 ▼
┌─────────────────┐ ┌──────────────────┐
│ Scan Directory  │ │ Load Baseline    │
└────────┬────────┘ └────────┬─────────┘
         │                   │
         ▼                   ▼
┌─────────────────┐ ┌──────────────────┐
│ Calculate Hashes│ │ Scan Directory   │
└────────┬────────┘ └────────┬─────────┘
         │                   │
         ▼                   ▼
┌─────────────────┐ ┌──────────────────┐
│ Save to JSON    │ │ Calculate Hashes │
└────────┬────────┘ └────────┬─────────┘
         │                   │
         │                   ▼
         │            ┌──────────────────┐
         │            │ Compare Hashes   │
         │            └────────┬─────────┘
         │                     │
         │                     ▼
         │            ┌──────────────────┐
         │            │ Detect Changes   │
         │            │ (Modified/       │
         │            │  Deleted/New)    │
         │            └────────┬─────────┘
         │                     │
         └──────────┬───────────┘
                    │
                    ▼
            ┌───────────────┐
            │ Log Changes   │
            └───────┬───────┘
                    │
                    ▼
            ┌───────────────┐
            │ Print Report  │
            └───────┬───────┘
                    │
                    ▼
            ┌───────────────┐
            │ Return to Menu│
            └───────────────┘
```

### Detailed Step-by-Step Flow

#### **Creating a Baseline (Option 1):**

1. **User Input**: User selects option 1 and provides directory path
2. **Validation**: System checks if directory exists
3. **Directory Scanning**: `scan_directory()` walks through all files
4. **Hash Calculation**: For each file, `calculate_file_hash()`:
   - Opens file in binary mode
   - Reads file in 8KB chunks
   - Updates SHA-256 hash object with each chunk
   - Returns final hash as hexadecimal string
5. **Storage**: All file paths and hashes saved to `baseline.json`
6. **Logging**: Log file initialized with header
7. **Output**: Summary printed showing total files processed

#### **Checking Integrity (Option 2):**

1. **User Input**: User selects option 2 and provides directory path
2. **Load Baseline**: `load_baseline()` reads `baseline.json`
3. **Current Scan**: System scans directory again and calculates current hashes
4. **Comparison**:
   - **For each file in baseline:**
     - If file not found → **DELETED**
     - If hash changed → **MODIFIED**
   - **For each current file:**
     - If not in baseline → **NEW**
5. **Logging**: Each change logged with timestamp
6. **Report**: Summary printed showing counts of changes

---

## Technical Explanation (IEEE Paper Methodology Section)

### Methodology

This section describes the design and implementation of a lightweight file integrity monitoring system using SHA-256 cryptographic hashing. The system employs a baseline comparison approach to detect unauthorized modifications, deletions, and additions to files within a monitored directory.

#### System Architecture

The system is structured in a modular design comprising four primary components:

1. **Hash Computation Module (`hash_utils.py`)**: Implements SHA-256 hash calculation using Python's `hashlib` library. Files are processed in 8KB chunks to optimize memory usage for large files. The module provides functions for directory traversal and hash computation, ensuring efficient processing of file hierarchies.

2. **Logging Module (`logger.py`)**: Implements a timestamped logging mechanism that records all detected changes. Each log entry contains: timestamp (YYYY-MM-DD HH:MM:SS format), file path, and change type (MODIFIED, DELETED, or NEW). Logs are appended to a text file to maintain a chronological audit trail.

3. **Monitoring Module (`monitor.py`)**: Contains the core integrity monitoring logic. The baseline creation process generates SHA-256 hashes for all files in the target directory and stores them in JSON format. The integrity checking process performs a three-way comparison:
   - **Hash Comparison**: Current file hashes are computed and compared against baseline hashes
   - **Presence Check**: Files present in baseline but absent in current scan are flagged as deleted
   - **Novelty Detection**: Files present in current scan but absent in baseline are flagged as new

4. **User Interface Module (`main.py`)**: Provides a command-line interface for user interaction, enabling baseline creation and integrity checking operations.

#### Hash Algorithm

The system utilizes SHA-256 (Secure Hash Algorithm 256-bit), a cryptographic hash function that produces a 256-bit (32-byte) hash value. SHA-256 exhibits the following properties:
- **Deterministic**: Same input always produces same output
- **Avalanche Effect**: Small input changes produce large hash changes
- **Collision Resistance**: Computationally infeasible to find two inputs with same hash
- **One-way Function**: Cannot derive original input from hash

#### Baseline Generation Process

The baseline creation algorithm operates as follows:

1. **Directory Traversal**: Recursive directory walk using `os.walk()` to enumerate all files
2. **Hash Computation**: For each file `f`, compute `H(f) = SHA256(f)` where `H(f)` is the hash value
3. **Storage**: Store mapping `{relative_path: hash_value}` in JSON format
4. **Normalization**: Use relative paths (relative to monitored directory) to ensure portability

#### Integrity Verification Process

The integrity checking algorithm performs the following operations:

1. **Baseline Loading**: Deserialize baseline hash mappings from JSON file
2. **Current State Capture**: Recompute hashes for all files in directory
3. **Set Operations**:
   - `Modified = {f | f ∈ Baseline ∩ Current ∧ H_baseline(f) ≠ H_current(f)}`
   - `Deleted = {f | f ∈ Baseline ∧ f ∉ Current}`
   - `New = {f | f ∈ Current ∧ f ∉ Baseline}`
4. **Change Logging**: For each detected change, append entry to log file with timestamp
5. **Report Generation**: Output summary statistics and detailed change list

#### Data Structures

- **Baseline Storage**: JSON object mapping relative file paths (strings) to SHA-256 hash values (hexadecimal strings)
- **Change Tracking**: Lists categorized by change type (modified, deleted, new)
- **Log Format**: Plain text with structured entries: `[TIMESTAMP] CHANGE_TYPE: FILE_PATH`

#### Performance Considerations

- **Chunked Reading**: Files processed in 8KB chunks to minimize memory footprint
- **Relative Path Storage**: Reduces storage overhead and improves portability
- **Incremental Comparison**: Only computes hashes for files that require verification
- **Sequential Processing**: Simple linear processing suitable for small to medium-sized directories

#### Limitations

- Single-threaded execution (no parallel processing)
- No real-time monitoring (requires manual execution)
- No network monitoring (local filesystem only)
- Baseline must be recreated if directory structure changes significantly

---

## Example Output

### Creating Baseline:
```
Creating baseline for directory: C:\TestFolder
Scanning files...
Found 5 file(s)
Calculating hashes...
  Processing: file1.txt
  Processing: file2.txt
  Processing: file3.txt
  Processing: subfolder\file4.txt
  Processing: subfolder\file5.txt

Baseline created successfully!
Total files in baseline: 5
Baseline saved to: baseline.json
```

### Checking Integrity:
```
Checking integrity for directory: C:\TestFolder
Baseline loaded: 5 file(s)
Scanning current files...
Comparing with baseline...
  MODIFIED: file2.txt
  NEW: file6.txt
  DELETED: file3.txt

==================================================
INTEGRITY CHECK SUMMARY
==================================================
Total files scanned: 5
Modified files: 1
Deleted files: 1
New files: 1

⚠ Changes detected! Check integrity_log.txt for details.
==================================================
```

## Understanding SHA-256

**SHA-256** stands for Secure Hash Algorithm 256-bit. It's like a fingerprint for files:
- Same file → Same hash (always)
- Different file → Different hash (almost always)
- Tiny change in file → Completely different hash
- Cannot reverse hash to get original file

**Example:**
- File content: "Hello"
- SHA-256 hash: `185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969`

If you change "Hello" to "hello", the hash completely changes!

## Troubleshooting

**Problem:** "Directory does not exist"
- **Solution:** Check the path spelling and make sure the directory exists

**Problem:** "No baseline found"
- **Solution:** Create a baseline first (Option 1) before checking integrity

**Problem:** "Error reading file"
- **Solution:** Make sure files are not locked by another program

## Future Enhancements (Optional)

- Real-time monitoring (watch for changes automatically)
- Email alerts when changes detected
- Support for multiple directories
- GUI interface
- Hash algorithm selection (MD5, SHA-512, etc.)

## License

This is an educational project. Feel free to use and modify as needed.

## Author Notes

This project is designed for beginners to understand:
- Cryptographic hashing concepts
- File system operations
- Modular programming
- JSON data storage
- Logging mechanisms

All code uses simple Python concepts - no advanced features required!
