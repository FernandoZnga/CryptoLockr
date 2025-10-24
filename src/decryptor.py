"""
CryptoLockr Decryption Module

This module handles file decryption using the saved encryption key.
For educational purposes only.
"""

import os
from pathlib import Path
from typing import List, Tuple
from cryptography.fernet import Fernet, InvalidToken


class FileDecryptor:
    """Handles file decryption operations."""
    
    def __init__(self, key: bytes):
        """
        Initialize the FileDecryptor with an encryption key.
        
        Args:
            key: The encryption key bytes
        """
        self.key = key
        self.cipher = Fernet(self.key)
    
    @classmethod
    def from_key_file(cls, key_file: str) -> 'FileDecryptor':
        """
        Create a FileDecryptor instance from a key file.
        
        Args:
            key_file: Path to the encryption key file
            
        Returns:
            FileDecryptor instance
            
        Raises:
            FileNotFoundError: If key file doesn't exist
            ValueError: If key file is invalid
        """
        if not os.path.exists(key_file):
            raise FileNotFoundError(f"Key file not found: {key_file}")
        
        with open(key_file, 'rb') as f:
            key = f.read()
        
        try:
            # Validate the key by creating a Fernet instance
            Fernet(key)
            return cls(key)
        except Exception as e:
            raise ValueError(f"Invalid key file: {str(e)}")
    
    def find_encrypted_files(self, directory: str = ".") -> List[Path]:
        """
        Find all encrypted files (with .locked extension) in the directory.
        
        Args:
            directory: Directory to search (default: current directory)
            
        Returns:
            List of Path objects for encrypted files
        """
        dir_path = Path(directory)
        encrypted_files = list(dir_path.glob("*.locked"))
        return sorted(encrypted_files)
    
    def decrypt_file(self, file_path: Path) -> Tuple[bool, str]:
        """
        Decrypt a single file.
        
        Args:
            file_path: Path to the encrypted file
            
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Read the encrypted file
            with open(file_path, 'rb') as f:
                encrypted_data = f.read()
            
            # Decrypt the data
            try:
                decrypted_data = self.cipher.decrypt(encrypted_data)
            except InvalidToken:
                return False, f"Failed to decrypt {file_path.name}: Invalid encryption key"
            
            # Get the original filename (remove .locked extension)
            original_path = file_path.with_suffix('')
            
            # Write decrypted data to original file
            with open(original_path, 'wb') as f:
                f.write(decrypted_data)
            
            # Remove the encrypted file
            os.remove(file_path)
            
            return True, f"Decrypted: {file_path.name} -> {original_path.name}"
        
        except Exception as e:
            return False, f"Failed to decrypt {file_path.name}: {str(e)}"
    
    def decrypt_files(self, directory: str = ".", dry_run: bool = False) -> dict:
        """
        Decrypt all encrypted files in the directory.
        
        Args:
            directory: Directory to search
            dry_run: If True, only simulate the operation
            
        Returns:
            Dictionary with operation statistics
        """
        encrypted_files = self.find_encrypted_files(directory)
        
        results = {
            'total': len(encrypted_files),
            'successful': 0,
            'failed': 0,
            'messages': []
        }
        
        if len(encrypted_files) == 0:
            results['messages'].append("[!] No encrypted files found")
            return results
        
        print(f"\n[*] Found {len(encrypted_files)} encrypted file(s)")
        
        if dry_run:
            print("[*] DRY RUN MODE - No files will be decrypted")
            for file_path in encrypted_files:
                original_name = file_path.with_suffix('').name
                print(f"    Would decrypt: {file_path.name} -> {original_name}")
                results['messages'].append(f"Would decrypt: {file_path.name} -> {original_name}")
            return results
        
        # Actual decryption
        for file_path in encrypted_files:
            success, message = self.decrypt_file(file_path)
            results['messages'].append(message)
            print(f"    {message}")
            
            if success:
                results['successful'] += 1
            else:
                results['failed'] += 1
        
        return results
