#!/bin/bash
# Setup Test Environment for CryptoLockr
# This script creates a safe testing environment with sample files

echo "================================================"
echo "  CryptoLockr Test Environment Setup"
echo "================================================"
echo ""

# Create test-environment directory
TEST_DIR="test-environment"

if [ -d "$TEST_DIR" ]; then
    echo "⚠️  Warning: $TEST_DIR already exists!"
    read -p "Do you want to remove it and start fresh? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$TEST_DIR"
        echo "✓ Removed existing $TEST_DIR"
    else
        echo "Aborted."
        exit 0
    fi
fi

# Create the directory
mkdir -p "$TEST_DIR"
cd "$TEST_DIR"

echo ""
echo "Creating test files..."

# Create various test files
cat > sample1.txt << 'EOF'
CryptoLockr Test File #1
========================

This is a sample text file for testing encryption.

Important: This file will be encrypted and then decrypted
to demonstrate the ransomware simulation tool.

Project: CryptoLockr
Purpose: Educational demonstration
EOF

cat > sample2.txt << 'EOF'
Test Document #2
================

Another sample file with different content.

Lorem ipsum dolor sit amet, consectetur adipiscing elit.
Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.

This file demonstrates that multiple files can be encrypted
in a single operation.
EOF

cat > notes.txt << 'EOF'
Random Notes
============

- Test encryption/decryption cycle
- Verify file integrity
- Check key management
- Practice safe testing procedures
EOF

cat > data.csv << 'EOF'
id,name,value
1,Test A,100
2,Test B,200
3,Test C,300
EOF

cat > config.json << 'EOF'
{
  "application": "CryptoLockr",
  "version": "1.0",
  "mode": "test",
  "settings": {
    "encryption": "fernet",
    "target_extensions": ["txt", "pdf", "csv", "json"]
  }
}
EOF

cat > document.md << 'EOF'
# Test Markdown Document

## Overview

This is a sample markdown document for testing purposes.

## Features

- **Encryption**: Demonstrates file encryption
- **Decryption**: Shows recovery process
- **Safety**: Multiple confirmation prompts

## Usage

Follow the usage guide in the documentation.
EOF

cat > report.html << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>Test Report</title>
</head>
<body>
    <h1>CryptoLockr Test Report</h1>
    <p>This is a sample HTML file for testing.</p>
    <ul>
        <li>Test encryption functionality</li>
        <li>Test decryption functionality</li>
        <li>Verify file integrity</li>
    </ul>
</body>
</html>
EOF

echo "✓ Created text files (sample1.txt, sample2.txt, notes.txt)"
echo "✓ Created CSV file (data.csv)"
echo "✓ Created JSON file (config.json)"
echo "✓ Created Markdown file (document.md)"
echo "✓ Created HTML file (report.html)"

echo ""
echo "================================================"
echo "  Setup Complete!"
echo "================================================"
echo ""
echo "Test environment created in: $TEST_DIR"
echo ""
echo "Next steps:"
echo "1. cd $TEST_DIR"
echo "2. Run: python ../../src/cryptolockr.py encrypt -e txt --dry-run"
echo "3. Run: python ../../src/cryptolockr.py encrypt -e txt"
echo "4. Run: python ../../src/cryptolockr.py decrypt -k encryption_key.key"
echo ""
echo "⚠️  Remember: This is for educational purposes only!"
echo ""
