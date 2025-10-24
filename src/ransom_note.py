"""
CryptoLockr Ransom Note Generator

This module generates realistic ransom notes for educational demonstrations.
For educational purposes only.
"""

import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List


class RansomNoteGenerator:
    """Generates ransom notes in various formats."""
    
    def __init__(self, victim_id: str = None):
        """
        Initialize the ransom note generator.
        
        Args:
            victim_id: Unique identifier for the "victim" (defaults to hostname)
        """
        if victim_id is None:
            try:
                import socket
                self.victim_id = socket.gethostname()
            except:
                self.victim_id = "UNKNOWN"
        else:
            self.victim_id = victim_id
        
        # Generate fake Bitcoin address (educational purposes)
        self.bitcoin_address = "1BoatSxBike3sWxTrain4Education5Only6789ABC"
        
        # Set "deadline" to 72 hours from now
        self.deadline = datetime.now() + timedelta(hours=72)
    
    def generate_html_note(self, encrypted_files: List[str], output_path: str = "README_RESTORE_FILES.html") -> str:
        """
        Generate an HTML ransom note.
        
        Args:
            encrypted_files: List of encrypted file names
            output_path: Path to save the HTML file
            
        Returns:
            Path to the generated HTML file
        """
        file_count = len(encrypted_files)
        deadline_str = self.deadline.strftime("%Y-%m-%d %H:%M:%S")
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚠️ EDUCATIONAL SIMULATION - Files Encrypted</title>
    <style>
        body {{
            background: linear-gradient(135deg, #1a1a1a 0%, #2d0000 100%);
            color: #ff0000;
            font-family: 'Courier New', monospace;
            padding: 20px;
            margin: 0;
        }}
        .container {{
            max-width: 800px;
            margin: 50px auto;
            background: #000;
            border: 3px solid #ff0000;
            padding: 30px;
            box-shadow: 0 0 30px rgba(255, 0, 0, 0.5);
        }}
        .warning-banner {{
            background: #ffcc00;
            color: #000;
            padding: 15px;
            text-align: center;
            font-weight: bold;
            font-size: 18px;
            margin: -30px -30px 30px -30px;
            border-bottom: 3px solid #ff0000;
        }}
        h1 {{
            text-align: center;
            font-size: 48px;
            margin: 0;
            text-shadow: 0 0 10px #ff0000;
        }}
        .skull {{
            text-align: center;
            font-size: 72px;
            margin: 20px 0;
        }}
        .important {{
            background: #330000;
            border-left: 4px solid #ff0000;
            padding: 15px;
            margin: 20px 0;
        }}
        .bitcoin {{
            background: #001a00;
            border: 2px solid #00ff00;
            color: #00ff00;
            padding: 15px;
            font-size: 16px;
            word-break: break-all;
            margin: 20px 0;
        }}
        .countdown {{
            text-align: center;
            font-size: 24px;
            color: #ffcc00;
            margin: 20px 0;
            padding: 20px;
            background: #1a0000;
            border: 2px solid #ffcc00;
        }}
        .file-list {{
            max-height: 200px;
            overflow-y: auto;
            background: #0a0a0a;
            padding: 10px;
            margin: 20px 0;
            border: 1px solid #ff0000;
            font-size: 12px;
        }}
        .instructions {{
            line-height: 1.8;
        }}
        .educational-note {{
            background: #003300;
            border: 2px solid #00ff00;
            color: #00ff00;
            padding: 20px;
            margin: 30px -30px -30px -30px;
            text-align: center;
        }}
        a {{
            color: #ff6666;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="warning-banner">
            🎓 EDUCATIONAL SIMULATION ONLY - NOT A REAL RANSOMWARE ATTACK 🎓
        </div>
        
        <div class="skull">☠️</div>
        <h1>YOUR FILES HAVE BEEN ENCRYPTED!</h1>
        
        <div class="important">
            <h2>What Happened?</h2>
            <p>Your important files have been encrypted with military-grade encryption algorithms (AES-128).</p>
            <p><strong>Files encrypted: {file_count}</strong></p>
            <p><strong>Victim ID: {self.victim_id}</strong></p>
            <p>Without our decryption software, you will <strong>NEVER</strong> be able to recover your files.</p>
        </div>
        
        <div class="countdown">
            ⏰ Time remaining to pay: <br>
            <strong>{deadline_str}</strong><br>
            <small>After this deadline, the price will DOUBLE!</small>
        </div>
        
        <div class="important">
            <h2>How to Recover Your Files?</h2>
            <div class="instructions">
                <p><strong>Step 1:</strong> Purchase Bitcoin worth $500 USD</p>
                <p><strong>Step 2:</strong> Send Bitcoin to this address:</p>
                <div class="bitcoin">
                    {self.bitcoin_address}
                </div>
                <p><strong>Step 3:</strong> After payment confirmation, you will receive the decryption key</p>
                <p><strong>Step 4:</strong> Use the decryption tool to restore your files</p>
            </div>
        </div>
        
        <div class="important">
            <h2>⚠️ WARNING - DO NOT:</h2>
            <ul>
                <li>❌ Try to decrypt files yourself - you will lose them forever</li>
                <li>❌ Contact authorities - we will delete your decryption key</li>
                <li>❌ Rename or move encrypted files - this will corrupt them</li>
                <li>❌ Use antivirus software - it cannot help you</li>
                <li>❌ Ignore this message - files will be deleted after 7 days</li>
            </ul>
        </div>
        
        <div class="file-list">
            <strong>Encrypted files:</strong><br>
"""
        
        # Add file list
        for file in encrypted_files[:50]:  # Limit to first 50 files
            html_content += f"            {file}<br>\n"
        
        if len(encrypted_files) > 50:
            html_content += f"            ... and {len(encrypted_files) - 50} more files<br>\n"
        
        html_content += """        </div>
        
        <div class="important">
            <h2>Frequently Asked Questions</h2>
            <p><strong>Q: Can I recover files without paying?</strong><br>
            A: No. The encryption is unbreakable without the unique key.</p>
            
            <p><strong>Q: What guarantee do I have you'll decrypt my files?</strong><br>
            A: Our reputation is our business. We always decrypt files after payment.</p>
            
            <p><strong>Q: How do I buy Bitcoin?</strong><br>
            A: Use exchanges like Coinbase, Binance, or Kraken.</p>
        </div>
        
        <div class="educational-note">
            <h2>📚 EDUCATIONAL CONTEXT 📚</h2>
            <p><strong>This is a SIMULATION for cybersecurity training purposes.</strong></p>
            <p>This demonstrates how ransomware presents itself to victims.</p>
            <p>The Bitcoin address is fake. No payment mechanism exists.</p>
            <p>Your files can be decrypted using the key file saved during encryption.</p>
            <p><em>Tool: CryptoLockr Educational Ransomware Simulator</em></p>
        </div>
    </div>
</body>
</html>"""
        
        # Write HTML file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return os.path.abspath(output_path)
    
    def generate_txt_note(self, encrypted_files: List[str], output_path: str = "README_RESTORE_FILES.txt") -> str:
        """
        Generate a plain text ransom note.
        
        Args:
            encrypted_files: List of encrypted file names
            output_path: Path to save the text file
            
        Returns:
            Path to the generated text file
        """
        file_count = len(encrypted_files)
        deadline_str = self.deadline.strftime("%Y-%m-%d %H:%M:%S")
        
        txt_content = f"""
{'='*70}
🎓 EDUCATIONAL SIMULATION ONLY - NOT A REAL RANSOMWARE ATTACK 🎓
{'='*70}

                    ☠️ YOUR FILES HAVE BEEN ENCRYPTED! ☠️

{'='*70}
WHAT HAPPENED?
{'='*70}

Your important files have been encrypted with military-grade encryption
algorithms (AES-128). Without our decryption software, you will NEVER
be able to recover your files.

Files encrypted: {file_count}
Victim ID: {self.victim_id}
Encryption Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

{'='*70}
TIME REMAINING TO PAY
{'='*70}

Deadline: {deadline_str}

After this deadline, the price will DOUBLE!
After 7 days, your decryption key will be DELETED FOREVER!

{'='*70}
HOW TO RECOVER YOUR FILES
{'='*70}

Step 1: Purchase Bitcoin worth $500 USD
Step 2: Send Bitcoin to this address:

        {self.bitcoin_address}

Step 3: After payment confirmation, you will receive the decryption key
Step 4: Use the decryption tool to restore your files

{'='*70}
⚠️ WARNING - DO NOT:
{'='*70}

❌ Try to decrypt files yourself - you will lose them forever
❌ Contact authorities - we will delete your decryption key
❌ Rename or move encrypted files - this will corrupt them
❌ Use antivirus software - it cannot help you
❌ Ignore this message - files will be deleted after 7 days

{'='*70}
ENCRYPTED FILES (first 50):
{'='*70}

"""
        
        # Add file list
        for file in encrypted_files[:50]:
            txt_content += f"{file}\n"
        
        if len(encrypted_files) > 50:
            txt_content += f"\n... and {len(encrypted_files) - 50} more files\n"
        
        txt_content += f"""
{'='*70}
FREQUENTLY ASKED QUESTIONS
{'='*70}

Q: Can I recover files without paying?
A: No. The encryption is unbreakable without the unique key.

Q: What guarantee do I have you'll decrypt my files?
A: Our reputation is our business. We always decrypt files after payment.

Q: How do I buy Bitcoin?
A: Use exchanges like Coinbase, Binance, or Kraken.

{'='*70}
📚 EDUCATIONAL CONTEXT 📚
{'='*70}

This is a SIMULATION for cybersecurity training purposes.
This demonstrates how ransomware presents itself to victims.

The Bitcoin address is fake. No payment mechanism exists.
Your files can be decrypted using the key file saved during encryption.

Tool: CryptoLockr Educational Ransomware Simulator

{'='*70}
"""
        
        # Write text file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(txt_content)
        
        return os.path.abspath(output_path)
    
    def generate_all_notes(self, encrypted_files: List[str], directory: str = ".") -> Dict[str, str]:
        """
        Generate both HTML and TXT ransom notes.
        
        Args:
            encrypted_files: List of encrypted file names
            directory: Directory to save notes in
            
        Returns:
            Dictionary with paths to generated notes
        """
        html_path = os.path.join(directory, "README_RESTORE_FILES.html")
        txt_path = os.path.join(directory, "README_RESTORE_FILES.txt")
        
        return {
            'html': self.generate_html_note(encrypted_files, html_path),
            'txt': self.generate_txt_note(encrypted_files, txt_path)
        }
