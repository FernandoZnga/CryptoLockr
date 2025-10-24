# CryptoLockr 🔒

A **controlled ransomware simulation tool** for educational purposes in cybersecurity and malware analysis.

## ⚠️ EDUCATIONAL PURPOSE ONLY ⚠️

**WARNING**: This tool is designed exclusively for educational purposes in controlled environments. It demonstrates ransomware encryption mechanics for cybersecurity learning and malware analysis training.

**DO NOT**:
- Use this tool on production systems
- Deploy this tool without explicit permission
- Use this tool maliciously or illegally
- Run this tool outside of isolated test environments

**Unauthorized use of this software may be illegal and is strictly prohibited.**

## Overview

CryptoLockr is a Python-based ransomware simulator that demonstrates file encryption techniques used by real ransomware. It encrypts files with specific extensions in a target directory using symmetric encryption (Fernet).

### Features

- 🔐 Symmetric encryption using Fernet (AES-128)
- 🎯 Target specific file extensions
- 🔑 Key generation and management
- 🔓 Decryption capability with correct key
- 🛡️ Built-in safety features and confirmations
- 📊 Dry-run mode for testing
- 🚨 Multiple warning prompts

**Phase 1 Features:**
- 📝 Realistic ransom note generation (HTML & TXT)
- 📈 Detailed encryption statistics and reports
- 🎯 File type prioritization (targets high-value files first)

**Phase 2 Features:**
- 🔍 System reconnaissance and enumeration
- 📡 Mock C2 communication simulation (NO actual network traffic)
- 📄 Complete attack lifecycle demonstration

## Installation

1. Clone this repository:
```bash
git clone https://github.com/FernandoZnga/CryptoLockr.git
cd CryptoLockr
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Encryption

Encrypt all `.txt` and `.pdf` files in the current directory:

```bash
python src/cryptolockr.py encrypt --extensions txt pdf
```

### Decryption

Decrypt files using the saved key:

```bash
python src/cryptolockr.py decrypt --key-file encryption_key.key
```

### Dry Run Mode

Preview what would be encrypted without actually encrypting:

```bash
python src/cryptolockr.py encrypt --extensions txt pdf --dry-run
```

### Safe Testing

Use the provided examples directory for safe testing:

```bash
cd examples/test-environment
python ../../src/cryptolockr.py encrypt --extensions txt
```

## How It Works

1. **Key Generation**: Creates a symmetric encryption key using Fernet
2. **File Discovery**: Scans the current directory for files matching target extensions
3. **Encryption**: Encrypts each file and replaces it with the encrypted version (adds `.locked` extension)
4. **Key Storage**: Saves the encryption key to a file (in real ransomware, this would be sent to attacker)
5. **Decryption**: Uses the saved key to decrypt and restore original files

## Project Structure

```
CryptoLockr/
├── src/
│   ├── cryptolockr.py      # Main CLI interface
│   ├── encryptor.py        # Encryption module
│   └── decryptor.py        # Decryption module
├── tests/                   # Unit tests
├── examples/                # Example test files
├── docs/                    # Additional documentation
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Safety Features

- **Confirmation prompts**: Requires explicit user confirmation
- **Directory restrictions**: Only works in current directory (no recursive traversal by default)
- **Dry-run mode**: Preview operations without executing
- **Key preservation**: Saves keys locally for recovery
- **Warning messages**: Multiple warnings about consequences

## Learning Objectives

This tool helps understand:

- Symmetric encryption algorithms
- File system manipulation
- Ransomware behavior patterns
- Cybersecurity defense mechanisms
- Incident response procedures

## Contributing

Contributions are welcome for educational improvements, better safety features, and documentation. Please ensure all contributions maintain the educational focus and safety-first approach.

## License

MIT License - See LICENSE file for details

## Disclaimer

The creators and contributors of this software are not responsible for any misuse or damage caused by this program. This tool is provided as-is for educational purposes only. Users are solely responsible for ensuring their use complies with all applicable laws and regulations.

---

**Remember**: Real ransomware is a serious crime. This tool is for learning how to defend against such threats.
