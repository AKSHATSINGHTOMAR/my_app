#!/usr/bin/env python3
"""
Utility functions for the application
"""

import json
import os
from typing import List, Dict, Any

def read_config(file_path: str) -> Dict[str, Any]:
    """Read configuration from JSON file"""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": "Config file not found"}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format"}

def write_log(message: str, log_file: str = "app.log"):
    """Write message to log file"""
    timestamp = __import__('datetime').datetime.now().isoformat()
    log_entry = f"[{timestamp}] {message}\n"
    
    with open(log_file, 'a') as f:
        f.write(log_entry)

def validate_email(email: str) -> bool:
    """Simple email validation"""
    return "@" in email and "." in email.split("@")[-1]

def format_currency(amount: float, currency: str = "USD") -> str:
    """Format amount as currency"""
    return f"{currency} {amount:.2f}"

class DataProcessor:
    """Process and transform data"""
    
    @staticmethod
    def filter_positive(numbers: List[float]) -> List[float]:
        return [n for n in numbers if n > 0]
    
    @staticmethod
    def calculate_average(numbers: List[float]) -> float:
        return sum(numbers) / len(numbers) if numbers else 0
    
    @staticmethod
    def group_by_range(numbers: List[int]) -> Dict[str, List[int]]:
        groups = {"low": [], "medium": [], "high": []}
        for num in numbers:
            if num < 30:
                groups["low"].append(num)
            elif num < 70:
                groups["medium"].append(num)
            else:
                groups["high"].append(num)
        return groups

def get_system_info():
    """Get basic system information"""
    return {
        "platform": os.name,
        "current_dir": os.getcwd(),
        "env_vars": len(os.environ),
        "python_path": os.sys.executable if hasattr(os, 'sys') else "unknown"
    }