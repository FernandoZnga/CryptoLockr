# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

CryptoLockr is an **educational ransomware simulation tool** for cybersecurity learning and malware analysis training. It demonstrates file encryption mechanics using Fernet (AES-128) symmetric encryption.

**⚠️ CRITICAL**: This is an educational tool only. All operations should be performed in isolated test environments. Never use on production systems or without explicit permission.

### New Features (Phase 1)
- **Ransom Note Generation**: Realistic HTML and TXT ransom notes with countdown timers, fake Bitcoin addresses, and psychological pressure tactics
- **Encryption Statistics**: Detailed reports showing files encrypted by type, total size, operation duration
- **File Prioritization**: Targets high-value files first (documents, databases) similar to real ransomware

### New Features (Phase 2)
- **System Reconnaissance**: Comprehensive system enumeration (OS, user, disk space, network info)
- **Mock C2 Communication**: Simulates command-and-control communications WITHOUT any actual network traffic
- **4-Phase Attack Lifecycle**: Reconnaissance → C2 Beacon → Target Analysis → Encryption

## Development Commands

### Setup

**Create and activate virtual environment:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Make main script executable (optional)
chmod +x src/cryptolockr.py
```

**To deactivate virtual environment:**
```bash
deactivate
```

### Running the Tool

**Encryption:**
```bash
# Basic encryption
python src/cryptolockr.py encrypt --extensions txt pdf

# Preview with dry-run (always test first)
python src/cryptolockr.py encrypt --extensions txt --dry-run

# Custom key file location
python src/cryptolockr.py encrypt -e txt -k my_key.key
```

**Decryption:**
```bash
# Decrypt files
python src/cryptolockr.py decrypt --key-file encryption_key.key

# Preview decryption
python src/cryptolockr.py decrypt -k encryption_key.key --dry-run
```

### Testing Environment

```bash
# Setup safe testing environment
cd examples/
./setup_test_env.sh

# Navigate to test environment
cd test-environment/

# Test encryption/decryption cycle
python ../../src/cryptolockr.py encrypt -e txt --dry-run
python ../../src/cryptolockr.py encrypt -e txt
python ../../src/cryptolockr.py decrypt -k encryption_key.key
```

### Master Class Demonstration

```bash
# Run automated demonstration script (9 steps)
cd examples/
./masterclass_demo.sh
```

This script provides a complete walkthrough:
1. Setup test environment
2. Examine target files
3. Dry run preview
4. Execute encryption with prioritization
5. Examine encrypted state
6. View ransom notes (HTML & TXT)
7. Analyze encryption statistics
8. Perform decryption
9. Verify file recovery

## Architecture

### Core Components

**CLI Interface** (`src/cryptolockr.py`)
- Main entry point with argparse-based command interface
- Handles user confirmation prompts (requires typing "YES" for safety)
- Routes to encryption or decryption operations
- Manages dry-run mode for safe testing

**Encryption Module** (`src/encryptor.py`)
- `FileEncryptor` class generates symmetric encryption keys using Fernet
- `find_target_files()`: Scans directory for files matching specified extensions
- `encrypt_file()`: Encrypts individual files, adds `.locked` extension, removes original
- `save_key()`: Persists encryption key to file (simulates key management)

**Decryption Module** (`src/decryptor.py`)
- `FileDecryptor` class loads keys from file
- `find_encrypted_files()`: Locates all `.locked` files
- `decrypt_file()`: Decrypts files and restores original names
- Handles `InvalidToken` exceptions for wrong keys

**Ransom Note Generator** (`src/ransom_note.py`)
- `RansomNoteGenerator` class creates realistic ransom demands
- `generate_html_note()`: Creates styled HTML ransom note with countdown, Bitcoin address, FAQ
- `generate_txt_note()`: Creates plain text version for terminals
- Uses hostname as "victim ID", generates fake Bitcoin address
- Includes prominent educational disclaimers

**Statistics Module** (`src/statistics.py`)
- `EncryptionStatistics` class tracks operation metrics
- Records files by type, total size, duration
- `generate_text_report()`: Human-readable incident reports
- `generate_json_report()`: Machine-readable data for analysis
- Useful for incident response training

**File Prioritization** (`src/file_priority.py`)
- `FilePrioritizer` class categorizes files by value
- Priority levels: CRITICAL (documents, databases), HIGH (images, archives), MEDIUM (code, configs)
- `sort_by_priority()`: Orders files for encryption (high-value first)
- `print_priority_summary()`: Shows target analysis before encryption

**System Reconnaissance** (`src/reconnaissance.py`)
- `SystemRecon` class performs safe system enumeration
- Collects: hostname, username, OS, disk space, network info, interesting directories
- `perform_full_recon()`: Complete reconnaissance workflow
- `generate_report()`: Human-readable reconnaissance report
- Demonstrates what ransomware learns during initial infection

**Mock C2 Communication** (`src/c2_communication.py`)
- `MockC2` class simulates command-and-control communications
- NO actual network traffic - all logged locally
- Simulates: initial beacon, encryption progress reports, key upload, completion notification
- Generates both human-readable logs and JSON for analysis
- Shows C2 communication patterns and attack timeline

### Data Flow

1. **Encryption Flow**: User confirms → Generate Fernet key → Find target files → Encrypt each file → Save encrypted file with `.locked` → Delete original → Save key to file
2. **Decryption Flow**: Load key from file → Find `.locked` files → Decrypt with key → Restore original filename → Delete `.locked` file

### Safety Mechanisms

- **Confirmation prompts**: All destructive operations require typing "YES" in all caps
- **Dry-run mode**: Preview operations without executing (`--dry-run` flag)
- **Non-recursive**: Only operates on current directory by default (not recursive)
- **Key preservation**: Encryption keys saved locally for recovery (educational purposes)
- **Extension filtering**: Skips already-encrypted `.locked` files

## Development Guidelines

### When Adding Features

- Maintain educational focus - this tool demonstrates concepts, not production-grade ransomware
- Add safety features, never remove them
- Test all changes in isolated `examples/test-environment` directory
- Update documentation in `docs/USAGE_GUIDE.md` for new features

### Code Style

- Use type hints (e.g., `List[Path]`, `Tuple[bool, str]`)
- Return structured results as dictionaries with statistics (`total`, `successful`, `failed`, `messages`)
- Print progress messages with prefixes: `[*]` info, `[+]` success, `[!]` warning/error
- Handle exceptions gracefully with informative error messages

### Error Handling

- Catch specific exceptions (`FileNotFoundError`, `InvalidToken`, `ValueError`)
- Return tuples of `(success: bool, message: str)` from file operations
- Aggregate results in operations that process multiple files
- Provide actionable error messages (e.g., "This may indicate: Incorrect encryption key")

## Project Structure

```
CryptoLockr/
├── src/
│   ├── cryptolockr.py    # CLI interface and main entry point
│   ├── encryptor.py      # Encryption logic (FileEncryptor class)
│   ├── decryptor.py      # Decryption logic (FileDecryptor class)
│   └── __init__.py
├── tests/                 # Unit tests (currently empty)
├── examples/              # Safe testing environment
│   ├── setup_test_env.sh # Script to create test files
│   └── README.md
├── docs/
│   └── USAGE_GUIDE.md    # Comprehensive usage documentation
├── requirements.txt       # Python dependencies (cryptography>=41.0.0)
└── README.md
```

## Educational Objectives

This tool demonstrates:
- **Symmetric encryption**: Fernet cipher (AES-128 in CBC mode)
- **File system operations**: Reading, writing, and replacing files
- **Key management**: Generation, storage, and retrieval of encryption keys
- **Ransomware patterns**: File discovery, bulk encryption, extension changes
- **Defense concepts**: Detection points, backup importance, key compromise scenarios

## Important Security Notes

- Real ransomware doesn't save keys locally (they're sent to C2 servers)
- Real ransomware uses asymmetric encryption (RSA + AES)
- Real ransomware includes persistence mechanisms, anti-analysis, and system-wide recursion
- This tool deliberately omits these features for safety
