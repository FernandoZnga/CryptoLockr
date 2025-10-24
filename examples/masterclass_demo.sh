#!/bin/bash
# CryptoLockr Master Class Demonstration Script
# This script demonstrates the full ransomware simulation workflow

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║        CryptoLockr Master Class Demonstration             ║"
echo "║         Educational Ransomware Simulator                  ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

# Check if virtual environment is active
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  Warning: Virtual environment not detected!"
    echo "Please activate the virtual environment first:"
    echo "  source ../venv/bin/activate"
    echo ""
    read -p "Continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Step 1: Setup
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 1: Setting up test environment"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if [ -d "test-environment" ]; then
    echo "Test environment already exists. Cleaning up..."
    rm -rf test-environment
fi

./setup_test_env.sh

echo ""
read -p "Press ENTER to continue to Step 2..."
clear

# Step 2: Show files before encryption
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 2: Examining target files"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Files in test environment:"
ls -lh test-environment/
echo ""
echo "Let's look at a sample file:"
echo "───────────────────────────────────────────────────────────"
head -15 test-environment/sample1.txt
echo "───────────────────────────────────────────────────────────"
echo ""
read -p "Press ENTER to continue to Step 3..."
clear

# Step 3: Dry run
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 3: Dry run - Preview encryption targets"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Running: python3 ../src/cryptolockr.py encrypt -e txt csv json md --dry-run"
echo ""

cd test-environment
python3 ../../src/cryptolockr.py encrypt -e txt csv json md --dry-run
cd ..

echo ""
read -p "Press ENTER to continue to Step 4..."
clear

# Step 4: Actual encryption
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 4: Performing encryption (simulation)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "⚠️  This will encrypt files in the test environment!"
echo "Watch for:"
echo "  • File prioritization (high-value files first)"
echo "  • Encryption statistics"
echo "  • Ransom note generation"
echo ""
read -p "Press ENTER to start encryption..."
echo ""

cd test-environment
echo "YES" | python3 ../../src/cryptolockr.py encrypt -e txt csv json md
cd ..

echo ""
read -p "Press ENTER to continue to Step 5..."
clear

# Step 5: Examine encrypted state
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 5: Examining the 'infected' system"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Files after encryption:"
ls -lh test-environment/
echo ""
echo "Notice:"
echo "  • Original files are gone"
echo "  • .locked files in their place"
echo "  • Ransom notes (README_RESTORE_FILES.*)"
echo "  • Encryption reports"
echo "  • Encryption key (saved locally for education)"
echo ""
read -p "Press ENTER to view the ransom note..."

# Step 6: View ransom note
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 6: The ransom note"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Text version:"
echo "───────────────────────────────────────────────────────────"
head -60 test-environment/README_RESTORE_FILES.txt
echo "───────────────────────────────────────────────────────────"
echo ""
echo "Opening HTML version in browser..."
open test-environment/README_RESTORE_FILES.html 2>/dev/null || echo "Could not open browser automatically"
echo ""
read -p "Press ENTER to continue to Step 7..."
clear

# Step 7: View statistics
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 7: Incident response - Analyzing the attack"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Encryption Report:"
echo "───────────────────────────────────────────────────────────"
cat test-environment/encryption_report.txt
echo "───────────────────────────────────────────────────────────"
echo ""
echo "This data helps security teams:"
echo "  • Understand scope of infection"
echo "  • Prioritize recovery efforts"
echo "  • Identify attack patterns"
echo "  • Document incident timeline"
echo ""
read -p "Press ENTER to continue to Step 8..."
clear

# Step 8: Recovery
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 8: Recovery - Decrypting files"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "In this simulation, we have the key (unrealistic!)"
echo "Real ransomware would require payment to get the key."
echo ""
read -p "Press ENTER to decrypt files..."
echo ""

cd test-environment
echo "YES" | python3 ../../src/cryptolockr.py decrypt -k encryption_key.key
cd ..

echo ""
read -p "Press ENTER to verify recovery..."
clear

# Step 9: Verification
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "STEP 9: Verification - Files restored"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Files after decryption:"
ls -lh test-environment/
echo ""
echo "Verifying file contents:"
echo "───────────────────────────────────────────────────────────"
head -15 test-environment/sample1.txt
echo "───────────────────────────────────────────────────────────"
echo ""
echo "✅ Files successfully restored!"
echo ""
read -p "Press ENTER to see key takeaways..."
clear

# Final summary
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "DEMONSTRATION COMPLETE - Key Takeaways"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🎓 What We Learned:"
echo ""
echo "1. Attack Mechanics:"
echo "   • File targeting (prioritizes valuable data)"
echo "   • Encryption process (symmetric crypto)"
echo "   • Ransom demands (psychological pressure)"
echo ""
echo "2. Defense Strategies:"
echo "   • Regular backups are CRITICAL"
echo "   • Monitor file system activity"
echo "   • User education about phishing"
echo "   • Network segmentation"
echo ""
echo "3. Incident Response:"
echo "   • Analyze attack artifacts"
echo "   • Document timeline"
echo "   • Isolate infected systems"
echo "   • Never pay the ransom!"
echo ""
echo "4. Real vs. Simulation:"
echo "   • Real ransomware doesn't save keys locally"
echo "   • Real ransomware spreads network-wide"
echo "   • Real ransomware has C2 communication"
echo "   • Recovery without key is nearly impossible"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Thank you for participating in this educational demonstration!"
echo ""
echo "To clean up: rm -rf test-environment"
echo ""
