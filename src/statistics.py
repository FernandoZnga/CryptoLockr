"""
CryptoLockr Statistics and Reporting Module

This module handles encryption statistics and generates detailed reports
for incident response training.
For educational purposes only.
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict
from collections import defaultdict


class EncryptionStatistics:
    """Tracks and reports encryption operation statistics."""
    
    def __init__(self):
        """Initialize statistics tracking."""
        self.start_time = datetime.now()
        self.end_time = None
        self.files_by_extension = defaultdict(list)
        self.total_size = 0
        self.successful_count = 0
        self.failed_count = 0
    
    def add_file(self, file_path: Path, success: bool = True):
        """
        Add a file to statistics.
        
        Args:
            file_path: Path to the file
            success: Whether encryption was successful
        """
        if success:
            self.successful_count += 1
            ext = file_path.suffix.lstrip('.')
            file_info = {
                'name': file_path.name,
                'size': os.path.getsize(file_path) if os.path.exists(file_path) else 0,
                'path': str(file_path)
            }
            self.files_by_extension[ext].append(file_info)
            self.total_size += file_info['size']
        else:
            self.failed_count += 1
    
    def finalize(self):
        """Mark the end of encryption operation."""
        self.end_time = datetime.now()
    
    def get_duration(self) -> str:
        """
        Get operation duration.
        
        Returns:
            Human-readable duration string
        """
        if self.end_time is None:
            self.finalize()
        
        duration = self.end_time - self.start_time
        seconds = duration.total_seconds()
        
        if seconds < 60:
            return f"{seconds:.2f} seconds"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"{minutes:.2f} minutes"
        else:
            hours = seconds / 3600
            return f"{hours:.2f} hours"
    
    def format_size(self, size_bytes: int) -> str:
        """
        Format file size in human-readable format.
        
        Args:
            size_bytes: Size in bytes
            
        Returns:
            Formatted size string
        """
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"
    
    def generate_text_report(self) -> str:
        """
        Generate a detailed text report.
        
        Returns:
            Formatted text report
        """
        if self.end_time is None:
            self.finalize()
        
        report = f"""
{'='*70}
CRYPTOLOCKR ENCRYPTION REPORT
{'='*70}

📅 Operation Details:
   Start Time:  {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}
   End Time:    {self.end_time.strftime('%Y-%m-%d %H:%M:%S')}
   Duration:    {self.get_duration()}

📊 Summary Statistics:
   Total Files Processed:  {self.successful_count + self.failed_count}
   Successfully Encrypted: {self.successful_count}
   Failed:                 {self.failed_count}
   Total Size Encrypted:   {self.format_size(self.total_size)}

📁 Files by Type:
"""
        
        # Sort by number of files (descending)
        sorted_exts = sorted(
            self.files_by_extension.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )
        
        for ext, files in sorted_exts:
            total_ext_size = sum(f['size'] for f in files)
            report += f"\n   .{ext:<10} {len(files):>4} files  {self.format_size(total_ext_size):>12}\n"
            for file_info in files[:5]:  # Show first 5 files
                report += f"      • {file_info['name']}\n"
            if len(files) > 5:
                report += f"      ... and {len(files) - 5} more\n"
        
        report += f"\n{'='*70}\n"
        report += "🎓 Educational Note: This report simulates what ransomware would\n"
        report += "   track during an attack. Use this data for incident response training.\n"
        report += f"{'='*70}\n"
        
        return report
    
    def generate_json_report(self) -> Dict:
        """
        Generate a JSON-formatted report.
        
        Returns:
            Dictionary with all statistics
        """
        if self.end_time is None:
            self.finalize()
        
        return {
            'operation': {
                'start_time': self.start_time.isoformat(),
                'end_time': self.end_time.isoformat(),
                'duration_seconds': (self.end_time - self.start_time).total_seconds()
            },
            'summary': {
                'total_files': self.successful_count + self.failed_count,
                'successful': self.successful_count,
                'failed': self.failed_count,
                'total_size_bytes': self.total_size,
                'total_size_formatted': self.format_size(self.total_size)
            },
            'files_by_extension': {
                ext: {
                    'count': len(files),
                    'total_size': sum(f['size'] for f in files),
                    'files': files
                }
                for ext, files in self.files_by_extension.items()
            }
        }
    
    def save_report(self, output_path: str = "encryption_report.txt", format: str = "text"):
        """
        Save report to file.
        
        Args:
            output_path: Path to save the report
            format: Report format ('text' or 'json')
        """
        if format == "json":
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.generate_json_report(), f, indent=2)
            print(f"[+] JSON report saved to: {output_path}")
        else:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(self.generate_text_report())
            print(f"[+] Text report saved to: {output_path}")
    
    def print_summary(self):
        """Print a brief summary to console."""
        print(f"\n{'='*60}")
        print(f"ENCRYPTION STATISTICS")
        print(f"{'='*60}")
        print(f"Duration: {self.get_duration()}")
        print(f"Files encrypted: {self.successful_count}")
        print(f"Total size: {self.format_size(self.total_size)}")
        print(f"File types affected: {len(self.files_by_extension)}")
        
        if self.files_by_extension:
            print(f"\nBreakdown by type:")
            sorted_exts = sorted(
                self.files_by_extension.items(),
                key=lambda x: len(x[1]),
                reverse=True
            )
            for ext, files in sorted_exts:
                print(f"  .{ext}: {len(files)} files")
