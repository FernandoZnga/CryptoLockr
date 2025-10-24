# CryptoLockr 🔒

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Educational](https://img.shields.io/badge/purpose-educational-yellow.svg)]()
[![Security](https://img.shields.io/badge/security-safe_simulation-brightgreen.svg)]()
[![Version](https://img.shields.io/badge/version-2.0-orange.svg)]()
[![Status](https://img.shields.io/badge/status-production_ready-success.svg)]()

A **comprehensive ransomware simulation tool** for educational purposes in cybersecurity training, malware analysis, and incident response practice.

## ⚠️ EDUCATIONAL PURPOSE ONLY ⚠️

**WARNING**: This tool is designed exclusively for educational purposes in controlled environments. It demonstrates ransomware encryption mechanics for cybersecurity learning and malware analysis training.

**DO NOT**:
- Use this tool on production systems
- Deploy this tool without explicit permission
- Use this tool maliciously or illegally
- Run this tool outside of isolated test environments

**Unauthorized use of this software may be illegal and is strictly prohibited.**

## Overview

CryptoLockr is a **production-ready educational ransomware simulator** that demonstrates a complete attack lifecycle with 4 realistic phases. Built for cybersecurity training, it simulates real ransomware behavior while maintaining strict educational safety with NO actual malicious capabilities.

### What Makes It Unique

- ✅ **Complete 4-Phase Attack Lifecycle** - Reconnaissance → C2 Communication → Target Analysis → Encryption
- ✅ **100% Safe Simulation** - No actual network traffic, no malicious behavior
- ✅ **Rich Educational Artifacts** - 9 types of output files for forensic analysis
- ✅ **Real-World Patterns** - Based on actual ransomware TTPs
- ✅ **Progress Visualization** - Real-time progress bar and phase indicators
- ✅ **Comprehensive Documentation** - Complete master class guide included

### Core Features

**Security & Safety:**
- 🛡️ Multiple confirmation prompts (type "YES" to proceed)
- 🧪 Dry-run mode for safe testing
- 🔒 Directory restrictions (non-recursive by default)
- ⚠️ Educational warnings throughout
- 🔑 Local key storage for recovery

**Encryption Engine:**
- 🔐 Symmetric encryption using Fernet (AES-128)
- 🎯 Target specific file extensions
- 🔓 Full decryption capability
- ⚡ Real-time progress visualization
- 📊 Detailed operation statistics

**Phase 1: Ransom & Statistics**
- 📝 Realistic ransom notes (HTML & TXT with countdown timers)
- 📈 Comprehensive encryption statistics
- 🎯 File type prioritization (high-value targets first)
- 📊 Text and JSON report generation

**Phase 2: Reconnaissance & C2**
- 🔍 System reconnaissance and enumeration
- 📡 Mock C2 communication (100% safe - NO actual network traffic)
- 🌐 Simulated beacon, progress updates, and key upload
- 📄 Complete 4-phase attack lifecycle
- 🕵️ Victim profiling and targeting

**Phase 3: Polish & Documentation**
- 📊 Real-time progress bar during encryption
- ⏱️ Realistic encryption delay simulation
- 📚 530+ line master class guide
- 🎓 Hands-on exercises and teaching materials
- 🔧 Comprehensive troubleshooting guide

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/FernandoZnga/CryptoLockr.git
cd CryptoLockr

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### Run Complete Demo

```bash
# Automated master class demonstration (9 steps)
cd examples/
./masterclass_demo.sh
```

### Manual Usage

```bash
# Setup test environment
cd examples/
./setup_test_env.sh
cd test-environment/

# Preview with dry-run
python3 ../../src/cryptolockr.py encrypt -e txt csv json md --dry-run

# Execute full encryption (4-phase attack)
python3 ../../src/cryptolockr.py encrypt -e txt csv json md

# Examine outputs
ls -la
open README_RESTORE_FILES.html  # View ransom note
cat recon_report.txt             # View reconnaissance
cat c2_communication.log         # View C2 logs

# Decrypt and recover
python3 ../../src/cryptolockr.py decrypt -k encryption_key.key
```

---

## The 4-Phase Attack Lifecycle

CryptoLockr simulates a complete ransomware attack with realistic phases:

### 📍 Phase 1: System Reconnaissance
- Enumerates system information (OS, user, hostname)
- Checks disk space and network configuration
- Identifies interesting directories
- Generates reconnaissance report

### 📡 Phase 2: C2 Communication (Simulated)
- Initial beacon to fake C2 server
- Reports victim information
- Simulates key upload
- Progress updates during encryption
- **⚠️ NO actual network traffic!**

### 🎯 Phase 3: Target Analysis
- Scans and categorizes files by type
- Prioritizes high-value targets:
  - **CRITICAL:** Documents, databases
  - **HIGH:** Images, archives, video
  - **MEDIUM:** Source code, configs
- Displays target summary

### 🔒 Phase 4: File Encryption
- Real-time progress bar
- Encrypts files in priority order
- Generates ransom notes (HTML & TXT)
- Creates detailed statistics reports
- Saves encryption key locally (educational)

---

## Output Files

After encryption, CryptoLockr generates comprehensive artifacts:

```
test-environment/
├── *.locked                          # Encrypted files
├── encryption_key.key                # Decryption key
├── README_RESTORE_FILES.html         # HTML ransom note
├── README_RESTORE_FILES.txt          # Text ransom note
├── encryption_report.txt             # Statistics (human-readable)
├── encryption_report.json            # Statistics (machine-readable)
├── recon_report.txt                  # Reconnaissance data
├── c2_communication.log              # C2 timeline
└── c2_communication.json             # C2 structured data
```

## Educational Value

### Learning Objectives

Classmates will learn:
- ✅ Complete ransomware attack lifecycle
- ✅ Reconnaissance techniques and OSINT
- ✅ C2 communication patterns
- ✅ File prioritization strategies
- ✅ Incident response procedures
- ✅ Forensic analysis of attack artifacts
- ✅ Defense-in-depth strategies
- ✅ Backup importance and recovery

### Teaching Applications

- **Cybersecurity Training** - Demonstrate real-world attack patterns
- **Malware Analysis** - Study ransomware behavior safely
- **Incident Response** - Practice forensic analysis
- **Red Team Exercises** - Simulate attack scenarios
- **Blue Team Training** - Identify detection opportunities
- **SOC Training** - Analyze attack artifacts and logs

## Project Structure

```
CryptoLockr/
├── src/
│   ├── cryptolockr.py         # CLI interface and main entry point
│   ├── encryptor.py           # Encryption orchestration with 4 phases
│   ├── decryptor.py           # File decryption
│   ├── reconnaissance.py      # System enumeration (Phase 1)
│   ├── c2_communication.py    # Mock C2 client (Phase 2)
│   ├── file_priority.py       # Target prioritization (Phase 3)
│   ├── statistics.py          # Metrics and reporting
│   ├── ransom_note.py         # Ransom note generation
│   └── __init__.py
├── examples/
│   ├── setup_test_env.sh      # Create test environment
│   ├── masterclass_demo.sh    # Automated demonstration
│   └── README.md
├── docs/
│   └── USAGE_GUIDE.md         # Comprehensive usage guide
├── tests/                      # Unit tests (empty)
├── MASTER_CLASS_GUIDE.md       # Complete teaching guide (530 lines)
├── PHASE1_IMPLEMENTATION.md    # Phase 1 technical details
├── PHASE2_IMPLEMENTATION.md    # Phase 2 technical details
├── WARP.md                     # Development guide
├── requirements.txt            # cryptography>=41.0.0
├── LICENSE                     # MIT License
└── README.md                   # This file
```

## Safety & Security Features

### Built-in Safeguards

- ✅ **Confirmation Prompts**: Type "YES" (all caps) to proceed with operations
- ✅ **Dry-Run Mode**: Preview all operations without execution
- ✅ **Directory Restrictions**: Non-recursive, limited to current directory
- ✅ **Key Preservation**: Encryption keys saved locally for easy recovery
- ✅ **Multiple Warnings**: Educational disclaimers throughout
- ✅ **No Network Traffic**: All C2 communication is simulated locally
- ✅ **No System Changes**: Only modifies files in test directory
- ✅ **Virtual Environment**: Isolated Python dependencies

### What This Tool Does NOT Do

- ❌ No actual network communication
- ❌ No system-wide file access
- ❌ No persistence mechanisms
- ❌ No privilege escalation
- ❌ No anti-analysis techniques
- ❌ No lateral movement
- ❌ No data exfiltration to external servers

## Documentation

### Comprehensive Guides

- **[MASTER_CLASS_GUIDE.md](MASTER_CLASS_GUIDE.md)** - Complete 530-line teaching guide with:
  - Detailed phase explanations
  - Teaching points and discussion topics
  - Hands-on exercises (4 complete exercises)
  - Presentation structure (80+ minutes)
  - Comparison with real ransomware
  - Student learning objectives

- **[USAGE_GUIDE.md](docs/USAGE_GUIDE.md)** - Detailed usage instructions
- **[PHASE1_IMPLEMENTATION.md](PHASE1_IMPLEMENTATION.md)** - Technical details of Phase 1
- **[PHASE2_IMPLEMENTATION.md](PHASE2_IMPLEMENTATION.md)** - Technical details of Phase 2
- **[WARP.md](WARP.md)** - Development and architecture guide

### Quick References

```bash
# View master class guide
cat MASTER_CLASS_GUIDE.md

# Run automated demo
cd examples/ && ./masterclass_demo.sh

# Setup test environment
cd examples/ && ./setup_test_env.sh
```

## Technical Specifications

- **Language:** Python 3.7+
- **Encryption:** Fernet (AES-128 in CBC mode with HMAC)
- **Dependencies:** cryptography>=41.0.0
- **Platforms:** macOS, Linux, Windows
- **License:** MIT

## Statistics

- **Total Lines of Code:** ~2,500+
- **Core Modules:** 7
- **Documentation Files:** 7 comprehensive guides
- **Output File Types:** 9 different artifacts
- **Attack Phases:** 4 realistic stages
- **Learning Objectives:** 10+ covered
- **Hands-On Exercises:** 4 complete exercises

## Contributing

Contributions welcome! Please focus on:
- Educational improvements
- Enhanced safety features  
- Better documentation
- Additional exercises
- Bug fixes

All contributions must maintain the educational focus and safety-first approach.

### Development Setup

```bash
git clone https://github.com/yourusername/CryptoLockr.git
cd CryptoLockr
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## License

MIT License - See LICENSE file for details

## ⚠️ Legal Disclaimer

**EDUCATIONAL PURPOSE ONLY**

This tool is designed exclusively for:
- Educational cybersecurity training
- Malware analysis learning
- Incident response practice
- Controlled security research

**PROHIBITED USES:**
- ❌ Deployment on production systems
- ❌ Use without explicit permission
- ❌ Malicious or illegal activities
- ❌ Unauthorized system access
- ❌ Any actual harmful intent

**LEGAL NOTICE:**

The creators and contributors of this software are not responsible for any misuse or damage caused by this program. This tool is provided as-is for educational purposes only. Unauthorized use of ransomware or ransomware simulators may violate computer fraud, cybercrime, and other laws. Users are solely responsible for ensuring their use complies with all applicable laws and regulations.

**Remember**: Real ransomware is a serious crime with severe legal consequences. This tool exists to help defenders understand and protect against such threats.

---

## Support

- 📖 Read the [Master Class Guide](MASTER_CLASS_GUIDE.md)
- 📚 Check the [Usage Guide](docs/USAGE_GUIDE.md)
- 🐛 Report issues on GitHub
- 💡 Suggest improvements via pull requests

---

## Acknowledgments

Built for cybersecurity education. Inspired by real-world ransomware analysis but designed with safety and education as the primary goals.

**Version:** 2.0 - Production Ready  
**Status:** ✅ Complete (Phases 1, 2, 3)  
**Purpose:** 🎓 Educational Cybersecurity Training

---

**Understanding how ransomware works is the first step in defending against it.** 🎓🔒
