#!/usr/bin/env python3
"""
CryptoLockr - Educational Ransomware Simulator

A controlled ransomware simulation tool for educational purposes.
WARNING: For educational use only in controlled environments.

Author: Educational Cybersecurity Project
License: MIT
"""

import argparse
import sys
import os
from pathlib import Path

from encryptor import FileEncryptor
from decryptor import FileDecryptor


BANNER = """
╔═══════════════════════════════════════════════════════════╗
║                    CryptoLockr 🔒                         ║
║           Educational Ransomware Simulator                ║
║                                                           ║
║  ⚠️  FOR EDUCATIONAL PURPOSES ONLY  ⚠️                   ║
║                                                           ║
║  This tool demonstrates ransomware encryption mechanics   ║
║  for cybersecurity learning and malware analysis.         ║
╚═══════════════════════════════════════════════════════════╝
"""

WARNING_MESSAGE = """
⚠️  WARNING ⚠️
This operation will ENCRYPT files in the current directory.
Encrypted files can only be recovered with the correct key.

Current directory: {}

{}
"""


def print_banner():
    """Print the application banner."""
    print(BANNER)


def get_user_confirmation(message: str) -> bool:
    """
    Get user confirmation before proceeding with dangerous operations.
    
    Args:
        message: The confirmation message to display
        
    Returns:
        True if user confirms, False otherwise
    """
    print(message)
    response = input("\nType 'YES' (in all caps) to continue: ").strip()
    return response == "YES"


def encrypt_command(args):
    """
    Handle the encrypt command.
    
    Args:
        args: Parsed command-line arguments
    """
    print_banner()
    
    current_dir = os.getcwd()
    extensions_str = ", ".join(args.extensions)
    
    # Show warning and get confirmation (unless in dry-run mode)
    if not args.dry_run:
        warning = WARNING_MESSAGE.format(
            current_dir,
            f"Target extensions: {extensions_str}"
        )
        
        if not get_user_confirmation(warning):
            print("\n[!] Operation cancelled by user.")
            sys.exit(0)
    
    # Create encryptor and perform encryption
    encryptor = FileEncryptor()
    
    print(f"\n[*] Starting encryption process...")
    print(f"[*] Target extensions: {extensions_str}")
    
    results = encryptor.encrypt_files(
        extensions=args.extensions,
        directory=args.directory,
        dry_run=args.dry_run
    )
    
    # Print results
    print(f"\n{'='*60}")
    print(f"ENCRYPTION COMPLETE")
    print(f"{'='*60}")
    print(f"Total files processed: {results['total']}")
    print(f"Successfully encrypted: {results['successful']}")
    print(f"Failed: {results['failed']}")
    
    # Save the key if actual encryption happened
    if not args.dry_run and results['successful'] > 0:
        key_file = args.key_file or "encryption_key.key"
        encryptor.save_key(key_file)
        print(f"\n{'='*60}")
        print(f"⚠️  IMPORTANT: Keep the key file safe!")
        print(f"{'='*60}")


def decrypt_command(args):
    """
    Handle the decrypt command.
    
    Args:
        args: Parsed command-line arguments
    """
    print_banner()
    
    # Load the decryptor from key file
    try:
        decryptor = FileDecryptor.from_key_file(args.key_file)
    except FileNotFoundError:
        print(f"[!] Error: Key file not found: {args.key_file}")
        print(f"[!] Cannot decrypt without the encryption key.")
        sys.exit(1)
    except ValueError as e:
        print(f"[!] Error: {str(e)}")
        sys.exit(1)
    
    current_dir = os.getcwd()
    
    # Show confirmation (unless in dry-run mode)
    if not args.dry_run:
        message = f"""
[*] Decryption Operation
    
Current directory: {current_dir}
Key file: {args.key_file}

This will decrypt all .locked files in the current directory.
"""
        if not get_user_confirmation(message):
            print("\n[!] Operation cancelled by user.")
            sys.exit(0)
    
    # Perform decryption
    print(f"\n[*] Starting decryption process...")
    
    results = decryptor.decrypt_files(
        directory=args.directory,
        dry_run=args.dry_run
    )
    
    # Print results
    print(f"\n{'='*60}")
    print(f"DECRYPTION COMPLETE")
    print(f"{'='*60}")
    print(f"Total files processed: {results['total']}")
    print(f"Successfully decrypted: {results['successful']}")
    print(f"Failed: {results['failed']}")
    
    if results['failed'] > 0:
        print(f"\n[!] Some files failed to decrypt. This may indicate:")
        print(f"    - Incorrect encryption key")
        print(f"    - Corrupted encrypted files")
        print(f"    - Files encrypted with a different key")


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description='CryptoLockr - Educational Ransomware Simulator',
        epilog='For educational purposes only. Use responsibly.'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Encrypt command
    encrypt_parser = subparsers.add_parser(
        'encrypt',
        help='Encrypt files with specified extensions'
    )
    encrypt_parser.add_argument(
        '--extensions', '-e',
        nargs='+',
        required=True,
        help='File extensions to target (e.g., txt pdf docx)'
    )
    encrypt_parser.add_argument(
        '--directory', '-d',
        default='.',
        help='Directory to search (default: current directory)'
    )
    encrypt_parser.add_argument(
        '--key-file', '-k',
        default='encryption_key.key',
        help='File to save the encryption key (default: encryption_key.key)'
    )
    encrypt_parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Simulate the operation without actually encrypting files'
    )
    
    # Decrypt command
    decrypt_parser = subparsers.add_parser(
        'decrypt',
        help='Decrypt files using the saved key'
    )
    decrypt_parser.add_argument(
        '--key-file', '-k',
        required=True,
        help='Path to the encryption key file'
    )
    decrypt_parser.add_argument(
        '--directory', '-d',
        default='.',
        help='Directory to search (default: current directory)'
    )
    decrypt_parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Simulate the operation without actually decrypting files'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Show help if no command specified
    if not args.command:
        parser.print_help()
        sys.exit(0)
    
    # Route to appropriate command handler
    if args.command == 'encrypt':
        encrypt_command(args)
    elif args.command == 'decrypt':
        decrypt_command(args)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Operation interrupted by user.")
        sys.exit(130)
    except Exception as e:
        print(f"\n[!] Unexpected error: {str(e)}")
        sys.exit(1)
