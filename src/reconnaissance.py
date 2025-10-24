"""
CryptoLockr System Reconnaissance Module

This module performs safe system enumeration similar to real ransomware
reconnaissance phase, collecting information about the target environment.
For educational purposes only.
"""

import os
import sys
import platform
import socket
from datetime import datetime
from pathlib import Path
from typing import Dict, List


class SystemRecon:
    """Performs system reconnaissance and enumeration."""
    
    def __init__(self):
        """Initialize reconnaissance module."""
        self.recon_data = {}
        self.start_time = datetime.now()
    
    def gather_system_info(self) -> Dict:
        """
        Gather basic system information.
        
        Returns:
            Dictionary with system information
        """
        info = {
            'timestamp': self.start_time.isoformat(),
            'hostname': self._get_hostname(),
            'username': self._get_username(),
            'os_info': self._get_os_info(),
            'platform': self._get_platform(),
            'python_version': self._get_python_version(),
            'home_directory': str(Path.home()),
            'current_directory': os.getcwd()
        }
        
        self.recon_data['system'] = info
        return info
    
    def _get_hostname(self) -> str:
        """Get system hostname."""
        try:
            return socket.gethostname()
        except:
            return "UNKNOWN"
    
    def _get_username(self) -> str:
        """Get current username."""
        try:
            return os.getlogin()
        except:
            try:
                return os.environ.get('USER') or os.environ.get('USERNAME') or "UNKNOWN"
            except:
                return "UNKNOWN"
    
    def _get_os_info(self) -> Dict:
        """Get operating system information."""
        return {
            'system': platform.system(),
            'release': platform.release(),
            'version': platform.version(),
            'machine': platform.machine(),
            'processor': platform.processor()
        }
    
    def _get_platform(self) -> str:
        """Get platform identifier."""
        return platform.platform()
    
    def _get_python_version(self) -> str:
        """Get Python version."""
        return sys.version
    
    def check_security_software(self) -> Dict:
        """
        Simulate checking for security software (educational).
        
        Note: This is a simulation. Real ransomware would check for:
        - Antivirus software
        - EDR solutions
        - Backup software
        - Security monitoring tools
        
        Returns:
            Dictionary with simulated security check results
        """
        # Educational simulation - we don't actually check for real security software
        simulated_checks = {
            'antivirus_detected': False,
            'edr_detected': False,
            'backup_software': False,
            'note': 'Simulated checks only - no actual security software enumeration performed'
        }
        
        self.recon_data['security_checks'] = simulated_checks
        return simulated_checks
    
    def enumerate_interesting_directories(self) -> List[str]:
        """
        List potentially interesting directories (educational).
        
        Returns:
            List of directory paths
        """
        interesting_dirs = []
        home = Path.home()
        
        # Common user directories
        potential_dirs = [
            home / 'Documents',
            home / 'Desktop',
            home / 'Downloads',
            home / 'Pictures',
            home / 'Videos',
            home / 'Music'
        ]
        
        # Check which ones exist
        for dir_path in potential_dirs:
            if dir_path.exists() and dir_path.is_dir():
                interesting_dirs.append(str(dir_path))
        
        self.recon_data['interesting_directories'] = interesting_dirs
        return interesting_dirs
    
    def check_disk_space(self) -> Dict:
        """
        Check available disk space.
        
        Returns:
            Dictionary with disk space information
        """
        try:
            import shutil
            total, used, free = shutil.disk_usage("/")
            
            disk_info = {
                'total_bytes': total,
                'used_bytes': used,
                'free_bytes': free,
                'total_gb': round(total / (1024**3), 2),
                'used_gb': round(used / (1024**3), 2),
                'free_gb': round(free / (1024**3), 2),
                'used_percent': round((used / total) * 100, 2)
            }
        except:
            disk_info = {'error': 'Could not retrieve disk information'}
        
        self.recon_data['disk_space'] = disk_info
        return disk_info
    
    def check_network_info(self) -> Dict:
        """
        Get basic network information.
        
        Returns:
            Dictionary with network information
        """
        network_info = {
            'hostname': self._get_hostname(),
            'ip_addresses': []
        }
        
        try:
            # Get all IP addresses
            hostname = socket.gethostname()
            ip_list = socket.gethostbyname_ex(hostname)[2]
            network_info['ip_addresses'] = ip_list
        except:
            network_info['ip_addresses'] = ['Could not determine']
        
        self.recon_data['network'] = network_info
        return network_info
    
    def generate_victim_id(self) -> str:
        """
        Generate a unique victim identifier.
        
        Returns:
            Victim ID string
        """
        hostname = self._get_hostname()
        username = self._get_username()
        
        # Create a simple victim ID (not cryptographically secure, for education)
        victim_id = f"{username}@{hostname}"
        
        self.recon_data['victim_id'] = victim_id
        return victim_id
    
    def perform_full_recon(self) -> Dict:
        """
        Perform complete reconnaissance.
        
        Returns:
            Dictionary with all reconnaissance data
        """
        print(f"[*] Starting system reconnaissance...")
        
        # Gather all information
        self.gather_system_info()
        print(f"[+] System information collected")
        
        self.check_security_software()
        print(f"[+] Security software checks completed (simulated)")
        
        self.enumerate_interesting_directories()
        print(f"[+] Interesting directories enumerated")
        
        self.check_disk_space()
        print(f"[+] Disk space checked")
        
        self.check_network_info()
        print(f"[+] Network information gathered")
        
        self.generate_victim_id()
        print(f"[+] Victim ID generated")
        
        return self.recon_data
    
    def generate_report(self) -> str:
        """
        Generate a human-readable reconnaissance report.
        
        Returns:
            Formatted report string
        """
        if not self.recon_data:
            self.perform_full_recon()
        
        report = f"""
{'='*70}
SYSTEM RECONNAISSANCE REPORT
{'='*70}

Timestamp: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}

🖥️  SYSTEM INFORMATION
{'─'*70}
Victim ID:        {self.recon_data.get('victim_id', 'N/A')}
Hostname:         {self.recon_data['system']['hostname']}
Username:         {self.recon_data['system']['username']}
Operating System: {self.recon_data['system']['os_info']['system']} {self.recon_data['system']['os_info']['release']}
Platform:         {self.recon_data['system']['platform']}
Home Directory:   {self.recon_data['system']['home_directory']}

💾 DISK SPACE
{'─'*70}
"""
        
        if 'disk_space' in self.recon_data and 'error' not in self.recon_data['disk_space']:
            ds = self.recon_data['disk_space']
            report += f"""Total Space:     {ds['total_gb']} GB
Used Space:      {ds['used_gb']} GB ({ds['used_percent']}%)
Free Space:      {ds['free_gb']} GB
"""
        else:
            report += "Could not retrieve disk information\n"
        
        report += f"""
🌐 NETWORK INFORMATION
{'─'*70}
Hostname:        {self.recon_data['network']['hostname']}
IP Addresses:    {', '.join(self.recon_data['network']['ip_addresses'])}

📁 INTERESTING DIRECTORIES ({len(self.recon_data['interesting_directories'])} found)
{'─'*70}
"""
        
        for dir_path in self.recon_data['interesting_directories']:
            report += f"  • {dir_path}\n"
        
        report += f"""
🛡️  SECURITY CHECKS
{'─'*70}
Note: {self.recon_data['security_checks']['note']}

{'='*70}
🎓 EDUCATIONAL NOTE
{'─'*70}
This reconnaissance simulates what real ransomware collects during the
initial infection phase. Attackers use this data to:
  • Identify high-value targets
  • Determine encryption strategy
  • Customize ransom demands
  • Plan lateral movement

Real ransomware would also check for:
  • Virtual machine/sandbox indicators
  • Debugger presence
  • Security monitoring tools
  • Backup software
  • Network shares

{'='*70}
"""
        
        return report
    
    def save_report(self, output_path: str = "recon_report.txt"):
        """
        Save reconnaissance report to file.
        
        Args:
            output_path: Path to save the report
        """
        report = self.generate_report()
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"[+] Reconnaissance report saved to: {output_path}")
