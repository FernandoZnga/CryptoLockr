"""
CryptoLockr Mock C2 Communication Module

This module simulates command-and-control (C2) communication
that ransomware uses to communicate with attacker servers.
For educational purposes only - NO actual network communication occurs.
"""

import json
import os
from datetime import datetime
from typing import Dict, List
from pathlib import Path


class MockC2:
    """Simulates ransomware C2 communication (no actual network calls)."""
    
    def __init__(self, log_file: str = "c2_communication.log"):
        """
        Initialize mock C2 client.
        
        Args:
            log_file: Path to save communication logs
        """
        self.log_file = log_file
        self.session_id = self._generate_session_id()
        self.c2_server = "mock-c2.ransomware-edu.local"  # Fake server
        self.communication_log = []
    
    def _generate_session_id(self) -> str:
        """
        Generate a unique session ID.
        
        Returns:
            Session ID string
        """
        import hashlib
        timestamp = str(datetime.now().timestamp())
        return hashlib.md5(timestamp.encode()).hexdigest()[:16]
    
    def log_communication(self, direction: str, message_type: str, data: Dict):
        """
        Log a simulated communication.
        
        Args:
            direction: 'OUTBOUND' or 'INBOUND'
            message_type: Type of message
            data: Message data
        """
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'session_id': self.session_id,
            'direction': direction,
            'message_type': message_type,
            'server': self.c2_server,
            'data': data
        }
        
        self.communication_log.append(log_entry)
    
    def beacon_home(self, victim_info: Dict) -> Dict:
        """
        Simulate initial beacon to C2 server.
        
        This is the first communication ransomware makes after infection.
        
        Args:
            victim_info: Information about the infected system
            
        Returns:
            Simulated server response
        """
        print(f"[*] Simulating C2 beacon...")
        
        # Log outbound beacon
        beacon_data = {
            'action': 'initial_beacon',
            'victim_id': victim_info.get('victim_id', 'UNKNOWN'),
            'hostname': victim_info.get('hostname', 'UNKNOWN'),
            'username': victim_info.get('username', 'UNKNOWN'),
            'os': victim_info.get('os', 'UNKNOWN'),
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'BEACON', beacon_data)
        
        # Simulate server response
        response = {
            'status': 'success',
            'session_id': self.session_id,
            'encryption_key_id': f"KEY-{self.session_id}",
            'ransom_amount': 500,  # USD
            'payment_deadline_hours': 72,
            'bitcoin_address': '1BoatSxBike3sWxTrain4Education5Only6789ABC'
        }
        
        self.log_communication('INBOUND', 'BEACON_ACK', response)
        print(f"[+] C2 beacon acknowledged (simulated)")
        
        return response
    
    def report_encryption_start(self, file_count: int, extensions: List[str]):
        """
        Report that encryption has started.
        
        Args:
            file_count: Number of files to encrypt
            extensions: File extensions being targeted
        """
        print(f"[*] Reporting encryption start to C2...")
        
        data = {
            'action': 'encryption_started',
            'target_file_count': file_count,
            'target_extensions': extensions,
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'ENCRYPTION_START', data)
    
    def report_encryption_progress(self, files_encrypted: int, total_files: int):
        """
        Report encryption progress.
        
        Args:
            files_encrypted: Number of files encrypted so far
            total_files: Total number of files
        """
        data = {
            'action': 'encryption_progress',
            'files_encrypted': files_encrypted,
            'total_files': total_files,
            'progress_percent': round((files_encrypted / total_files) * 100, 2) if total_files > 0 else 0,
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'PROGRESS_UPDATE', data)
    
    def upload_encryption_key(self, key_data: str):
        """
        Simulate uploading encryption key to C2 server.
        
        In real ransomware, this is how attackers obtain the key
        needed to decrypt victims' files.
        
        Args:
            key_data: Encryption key (base64 encoded)
        """
        print(f"[*] Simulating key upload to C2...")
        
        data = {
            'action': 'key_upload',
            'key_id': f"KEY-{self.session_id}",
            'key_data': '[REDACTED - Not logged for safety]',  # Don't actually log the key
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'KEY_UPLOAD', data)
        
        # Simulate server confirmation
        response = {
            'status': 'received',
            'key_id': f"KEY-{self.session_id}",
            'stored': True
        }
        
        self.log_communication('INBOUND', 'KEY_ACK', response)
        print(f"[+] Key upload acknowledged (simulated)")
    
    def report_encryption_complete(self, stats: Dict):
        """
        Report that encryption is complete.
        
        Args:
            stats: Encryption statistics
        """
        print(f"[*] Reporting encryption completion to C2...")
        
        data = {
            'action': 'encryption_complete',
            'files_encrypted': stats.get('successful', 0),
            'files_failed': stats.get('failed', 0),
            'total_size_bytes': stats.get('total_size', 0),
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'ENCRYPTION_COMPLETE', data)
        
        # Simulate server response
        response = {
            'status': 'confirmed',
            'ransom_note_url': f"https://darkweb-edu.onion/victim/{self.session_id}",
            'payment_portal': f"https://payment-edu.onion/{self.session_id}"
        }
        
        self.log_communication('INBOUND', 'COMPLETION_ACK', response)
        print(f"[+] Encryption completion acknowledged (simulated)")
    
    def request_decryption_key(self, payment_proof: str = None):
        """
        Simulate requesting decryption key after payment.
        
        Args:
            payment_proof: Proof of payment (transaction ID)
            
        Returns:
            Simulated server response
        """
        data = {
            'action': 'request_decryption',
            'payment_proof': payment_proof or 'NONE',
            'timestamp': datetime.now().isoformat()
        }
        
        self.log_communication('OUTBOUND', 'DECRYPT_REQUEST', data)
        
        # In real ransomware, they might or might not provide the key
        # This simulation assumes they do (for educational purposes)
        response = {
            'status': 'approved' if payment_proof else 'payment_required',
            'decryption_key': '[DECRYPTION_KEY_WOULD_BE_HERE]' if payment_proof else None
        }
        
        self.log_communication('INBOUND', 'DECRYPT_RESPONSE', response)
        
        return response
    
    def generate_log_report(self) -> str:
        """
        Generate a human-readable C2 communication report.
        
        Returns:
            Formatted report string
        """
        report = f"""
{'='*70}
C2 COMMUNICATION LOG
{'='*70}

Session ID:       {self.session_id}
C2 Server:        {self.c2_server}
Total Messages:   {len(self.communication_log)}

{'='*70}
COMMUNICATION TIMELINE
{'='*70}

"""
        
        for i, entry in enumerate(self.communication_log, 1):
            timestamp = datetime.fromisoformat(entry['timestamp']).strftime('%H:%M:%S')
            direction_symbol = '→' if entry['direction'] == 'OUTBOUND' else '←'
            
            report += f"{i}. [{timestamp}] {direction_symbol} {entry['message_type']}\n"
            report += f"   Direction: {entry['direction']}\n"
            
            # Add relevant data
            if entry['message_type'] == 'BEACON':
                report += f"   Victim ID: {entry['data'].get('victim_id')}\n"
                report += f"   Hostname: {entry['data'].get('hostname')}\n"
            elif entry['message_type'] == 'ENCRYPTION_COMPLETE':
                report += f"   Files Encrypted: {entry['data'].get('files_encrypted')}\n"
                report += f"   Files Failed: {entry['data'].get('files_failed')}\n"
            
            report += "\n"
        
        report += f"""{'='*70}
🎓 EDUCATIONAL NOTE
{'─'*70}
This log simulates C2 communication WITHOUT making any actual network
connections. Real ransomware would:

  • Use HTTPS/TLS to hide communication
  • Communicate with Tor hidden services
  • Use domain generation algorithms (DGA)
  • Implement anti-analysis techniques
  • Exfiltrate sensitive data before encryption
  • Receive commands from operators

This simulation demonstrates:
  • What data ransomware sends to attackers
  • Communication patterns and timing
  • How encryption keys are handled
  • Command-and-control flow

{'='*70}
"""
        
        return report
    
    def save_logs(self):
        """Save communication logs to file in multiple formats."""
        # Save human-readable log
        report = self.generate_log_report()
        with open(self.log_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"[+] C2 communication log saved to: {self.log_file}")
        
        # Save JSON log for analysis
        json_log_file = self.log_file.replace('.log', '.json')
        with open(json_log_file, 'w', encoding='utf-8') as f:
            json.dump({
                'session_id': self.session_id,
                'c2_server': self.c2_server,
                'communications': self.communication_log
            }, f, indent=2)
        print(f"[+] C2 JSON log saved to: {json_log_file}")
    
    def print_summary(self):
        """Print a brief summary of C2 activity."""
        outbound = sum(1 for entry in self.communication_log if entry['direction'] == 'OUTBOUND')
        inbound = sum(1 for entry in self.communication_log if entry['direction'] == 'INBOUND')
        
        print(f"\n{'='*60}")
        print(f"C2 COMMUNICATION SUMMARY")
        print(f"{'='*60}")
        print(f"Session ID:      {self.session_id}")
        print(f"C2 Server:       {self.c2_server} (simulated)")
        print(f"Total Messages:  {len(self.communication_log)}")
        print(f"Outbound:        {outbound}")
        print(f"Inbound:         {inbound}")
        print(f"Status:          ⚠️  All communication simulated - no actual network traffic")
