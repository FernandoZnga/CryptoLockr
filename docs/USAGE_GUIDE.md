# CryptoLockr Usage Guide

## Quick Start

### Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Make the script executable (optional):**
   ```bash
   chmod +x src/cryptolockr.py
   ```

## Command Reference

### Encrypt Command

Encrypt files with specific extensions in the current directory.

```bash
python src/cryptolockr.py encrypt --extensions <ext1> <ext2> ... [options]
```

**Options:**
- `--extensions, -e`: File extensions to target (required)
- `--directory, -d`: Target directory (default: current directory)
- `--key-file, -k`: Path to save encryption key (default: encryption_key.key)
- `--dry-run`: Preview operation without encrypting

**Examples:**

```bash
# Encrypt all .txt files
python src/cryptolockr.py encrypt -e txt

# Encrypt multiple file types
python src/cryptolockr.py encrypt -e txt pdf docx

# Dry run to preview
python src/cryptolockr.py encrypt -e txt --dry-run

# Custom key file location
python src/cryptolockr.py encrypt -e txt -k my_key.key
```

### Decrypt Command

Decrypt files using the saved encryption key.

```bash
python src/cryptolockr.py decrypt --key-file <key_file> [options]
```

**Options:**
- `--key-file, -k`: Path to encryption key file (required)
- `--directory, -d`: Target directory (default: current directory)
- `--dry-run`: Preview operation without decrypting

**Examples:**

```bash
# Decrypt files with default key
python src/cryptolockr.py decrypt -k encryption_key.key

# Dry run to preview
python src/cryptolockr.py decrypt -k encryption_key.key --dry-run

# Use custom key file
python src/cryptolockr.py decrypt -k my_key.key
```

## Safe Testing Workflow

### Step 1: Create a Test Environment

```bash
# Create a test directory
mkdir test-environment
cd test-environment

# Create some test files
echo "This is a test document" > test1.txt
echo "Another test file" > test2.txt
echo "Important data" > document.pdf
```

### Step 2: Test with Dry Run

```bash
# Preview what would be encrypted
python ../src/cryptolockr.py encrypt -e txt pdf --dry-run
```

### Step 3: Perform Encryption

```bash
# Encrypt the files
python ../src/cryptolockr.py encrypt -e txt pdf
```

You will be prompted to type "YES" to confirm. After encryption:
- Original files are replaced with `.locked` versions
- An `encryption_key.key` file is created
- **Keep this key file safe!**

### Step 4: Verify Encryption

```bash
# List files to see .locked versions
ls -la
```

### Step 5: Test Decryption

```bash
# Decrypt files
python ../src/cryptolockr.py decrypt -k encryption_key.key
```

### Step 6: Verify Recovery

```bash
# Check that original files are restored
cat test1.txt
cat test2.txt
```

## Understanding the Process

### What Happens During Encryption? (Complete Attack Lifecycle)

CryptoLockr now simulates a complete ransomware attack with **4 phases**:

#### Phase 1: System Reconnaissance
1. **System Enumeration**: Collects hostname, username, OS information
2. **Disk Analysis**: Checks available disk space
3. **Network Info**: Gathers IP addresses
4. **Directory Discovery**: Finds interesting directories (Documents, Desktop, etc.)
5. **Report Generation**: Creates `recon_report.txt`

#### Phase 2: C2 Communication (Simulated)
1. **Initial Beacon**: "Checks in" with fake C2 server
2. **Victim Registration**: Sends system information
3. **Receives Instructions**: Gets ransom amount, Bitcoin address
4. **Progress Reporting**: Updates C2 during encryption
5. **Key Upload**: Simulates sending encryption key to attackers

*Note: All C2 communication is simulated locally - NO actual network traffic!*

#### Phase 3: Target Analysis & Prioritization
1. **File Discovery**: Scans for files matching target extensions
2. **Categorization**: Groups files by type (documents, images, etc.)
3. **Priority Sorting**: Orders files by value
   - CRITICAL: Documents, databases
   - HIGH: Images, archives, video
   - MEDIUM: Source code, configs
4. **Target Summary**: Displays prioritization analysis

#### Phase 4: File Encryption
1. **Key Generation**: Creates Fernet encryption key
2. **Progress Visualization**: Shows real-time progress bar
3. **Encryption**: Each file is:
   - Read into memory
   - Encrypted using the Fernet cipher
   - Saved with a `.locked` extension
   - Original file is deleted
4. **Ransom Notes**: Generates HTML and TXT ransom notes
5. **Statistics**: Creates detailed encryption reports
6. **Key Storage**: Saves encryption key locally (educational only)
7. **C2 Completion**: Reports success to C2 (simulated)

### What Happens During Decryption?

1. **Key Loading**: The encryption key is loaded from the key file
2. **File Discovery**: The tool finds all `.locked` files
3. **Decryption**: Each encrypted file is:
   - Read into memory
   - Decrypted using the Fernet cipher
   - Saved with original filename (`.locked` removed)
   - Encrypted file is deleted

## Safety Features

### Confirmation Prompts

Before any destructive operation, you must type "YES" (all caps) to confirm.

### Dry Run Mode

Always test with `--dry-run` first to preview operations:

```bash
python src/cryptolockr.py encrypt -e txt --dry-run
```

### Directory Restrictions

By default, the tool only operates in the current directory (non-recursive).

### Key Preservation

Encryption keys are always saved locally, allowing recovery.

## Output Files

After encryption, CryptoLockr generates multiple files for analysis:

### Attack Artifacts
```
test-environment/
├── *.locked                          # Encrypted files
├── encryption_key.key                # Encryption key (local)
├── README_RESTORE_FILES.html         # HTML ransom note
├── README_RESTORE_FILES.txt          # Text ransom note
├── encryption_report.txt             # Statistics (text)
├── encryption_report.json            # Statistics (JSON)
├── recon_report.txt                  # Reconnaissance report
├── c2_communication.log              # C2 timeline (text)
└── c2_communication.json             # C2 log (JSON)
```

### File Descriptions

**Ransom Notes:**
- `README_RESTORE_FILES.html` - Styled ransom demand with countdown, Bitcoin address, FAQ
- `README_RESTORE_FILES.txt` - Plain text version

**Statistics Reports:**
- `encryption_report.txt` - Human-readable summary with file breakdowns
- `encryption_report.json` - Machine-readable data for analysis tools

**Attack Intelligence:**
- `recon_report.txt` - System information collected during reconnaissance
- `c2_communication.log` - Timeline of C2 communications
- `c2_communication.json` - Structured C2 data for forensic analysis

**Recovery:**
- `encryption_key.key` - Encryption key (saved locally for education)

### Viewing Output Files

```bash
# View ransom note in browser
open README_RESTORE_FILES.html

# Read text ransom note
cat README_RESTORE_FILES.txt

# Analyze reconnaissance
cat recon_report.txt

# Review C2 communications
cat c2_communication.log

# Check encryption statistics
cat encryption_report.txt

# Parse JSON for programmatic analysis
jq . c2_communication.json
jq . encryption_report.json
```

## Best Practices

### For Learning

1. ✅ Always use in isolated test directories
2. ✅ Start with dry-run mode
3. ✅ Use copies of files, never originals
4. ✅ Keep encryption keys in a safe location
5. ✅ Document your experiments

### For Demonstrations

1. ✅ Clearly explain the educational purpose
2. ✅ Use non-sensitive test data
3. ✅ Show both encryption and decryption
4. ✅ Emphasize the importance of key management
5. ✅ Discuss real-world ransomware implications

## Troubleshooting

### "No files found with extensions"

- Check that files with the specified extensions exist
- Verify you're in the correct directory
- Make sure files don't already have `.locked` extension

### "Key file not found"

- Ensure the key file exists at the specified path
- Use absolute or correct relative path
- Check file permissions

### "Failed to decrypt: Invalid encryption key"

- Verify you're using the correct key file
- Files may have been encrypted with a different key
- Key file may be corrupted

### "Permission denied"

- Check file/directory permissions
- Ensure you have write access to the directory
- Try running with appropriate permissions

## Advanced Usage

### Scripting

You can integrate CryptoLockr into scripts:

```bash
#!/bin/bash

# Setup test environment
mkdir -p test-dir
cd test-dir
echo "test" > file1.txt
echo "test" > file2.txt

# Encrypt (requires piping YES)
echo "YES" | python ../src/cryptolockr.py encrypt -e txt

# Decrypt
echo "YES" | python ../src/cryptolockr.py decrypt -k encryption_key.key

cd ..
```

### Analyzing Encrypted Files

Encrypted files are binary data. You can examine them:

```bash
# View encrypted file (will show gibberish)
cat file.txt.locked

# Check file type
file file.txt.locked

# View hex dump
xxd file.txt.locked | head
```

## Educational Exercises

### Exercise 1: Basic Encryption/Decryption

1. Create 3 text files with different content
2. Encrypt them with CryptoLockr
3. Verify they're encrypted (can't read them)
4. Decrypt and verify content is restored

### Exercise 2: Key Management

1. Encrypt files and save the key
2. Try to decrypt with a different/wrong key
3. Observe what happens
4. Discuss key management importance

### Exercise 3: Multiple File Types

1. Create files with different extensions (.txt, .pdf, .docx)
2. Encrypt only specific types
3. Observe which files are affected
4. Discuss targeted ransomware behavior

### Exercise 4: Incident Response

1. Simulate a ransomware attack
2. Practice identifying encrypted files
3. Locate and secure the encryption key
4. Perform recovery procedures
5. Document the incident response process

## Real-World Connections

### How This Relates to Actual Ransomware

**Similarities:**
- File encryption mechanism
- Key management concepts
- File extension changes
- Bulk file operations

**Differences:**
- Real ransomware doesn't save keys locally
- Real ransomware is often recursive/system-wide
- Real ransomware includes C2 communication
- Real ransomware has persistence mechanisms
- Real ransomware includes anti-analysis techniques

### Defense Strategies

Understanding CryptoLockr helps you learn to:
- Detect file encryption activity
- Implement backup strategies
- Monitor file system changes
- Practice incident response
- Understand encryption indicators
- Test detection mechanisms

## Additional Resources

### Learning More

- [MITRE ATT&CK - Ransomware](https://attack.mitre.org/techniques/T1486/)
- [NIST Ransomware Guide](https://www.nist.gov/itl/smallbusinesscyber/guidance-topic/ransomware)
- [CISA Ransomware Guide](https://www.cisa.gov/ransomware)

### Related Topics

- Symmetric vs Asymmetric Encryption
- Incident Response Procedures
- Backup and Recovery Strategies
- Malware Analysis Techniques
- Digital Forensics

---

**Remember**: This tool is for educational purposes only. Understanding how ransomware works helps us build better defenses against it.
