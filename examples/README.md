# CryptoLockr Examples

This directory contains example files and scripts for safely testing CryptoLockr.

## Quick Start

### Automated Setup

Run the setup script to create a test environment with sample files:

```bash
cd examples
bash setup_test_env.sh
```

This will create a `test-environment/` directory with various test files.

### Manual Setup

If you prefer to create your own test environment:

```bash
cd examples
mkdir my-test
cd my-test

# Create some test files
echo "Test content" > test1.txt
echo "More test content" > test2.txt

# Test the tool
python ../../src/cryptolockr.py encrypt -e txt --dry-run
```

## Example Workflows

### Example 1: Basic Encryption/Decryption

```bash
# Setup
cd examples
bash setup_test_env.sh
cd test-environment

# Preview encryption
python ../../src/cryptolockr.py encrypt -e txt --dry-run

# Encrypt text files
python ../../src/cryptolockr.py encrypt -e txt

# List encrypted files
ls -la *.locked

# Decrypt files
python ../../src/cryptolockr.py decrypt -k encryption_key.key

# Verify restoration
cat sample1.txt
```

### Example 2: Multiple File Types

```bash
cd examples/test-environment

# Encrypt multiple file types
python ../../src/cryptolockr.py encrypt -e txt csv json

# Decrypt all
python ../../src/cryptolockr.py decrypt -k encryption_key.key
```

### Example 3: Testing Key Loss

```bash
cd examples/test-environment

# Encrypt files
python ../../src/cryptolockr.py encrypt -e txt

# Try to decrypt without the correct key (this will fail)
# Create a dummy key file
echo "wrong_key" > wrong_key.key

# Attempt decryption (will fail)
python ../../src/cryptolockr.py decrypt -k wrong_key.key

# Use correct key
python ../../src/cryptolockr.py decrypt -k encryption_key.key
```

## Safety Tips

1. **Always work in the examples directory** - Never run tests in important directories
2. **Use dry-run first** - Preview operations before executing
3. **Keep backups** - The setup script can regenerate test files
4. **Test recovery** - Always verify you can decrypt files before moving on
5. **Document findings** - Take notes on what you observe

## Test Files Included

After running `setup_test_env.sh`, you'll have:

- `sample1.txt` - Basic text file
- `sample2.txt` - Text file with different content
- `notes.txt` - Short text file
- `data.csv` - CSV data file
- `config.json` - JSON configuration file
- `document.md` - Markdown document
- `report.html` - HTML file

## Cleanup

To remove the test environment and start fresh:

```bash
cd examples
rm -rf test-environment
bash setup_test_env.sh
```

## Educational Exercises

### Exercise 1: File Type Targeting

Encrypt only certain file types and observe which files are affected.

### Exercise 2: Encryption Analysis

1. Encrypt a file
2. Compare the encrypted file size to the original
3. Try to read the encrypted file with a text editor
4. Discuss what you observe

### Exercise 3: Key Management

1. Encrypt files and save the key to a custom location
2. Practice secure key storage
3. Attempt decryption from a different directory

### Exercise 4: Incident Response Simulation

1. Simulate a ransomware incident
2. Document the encrypted files
3. Create an incident response plan
4. Execute recovery procedures

---

**Remember**: These examples are for educational purposes in a controlled environment.
