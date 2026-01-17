"""
Core log tracing functions
"""

import re
from asyncio import log
from datetime import datetime
from typing import Dict, List, Optional, Tuple


def parse_log_line(line: str) -> Optional[Dict]:
    """
    Parse a log line into structured data.
    
    Args:
        line: Log line string
        
    Returns:
        Dictionary with timestamp, level, message, or None if parsing fails
        
    Example:
        >>> parse_log_line("2024-01-01 10:00:00 INFO Starting app")
        {'timestamp': '2024-01-01 10:00:00', 'level': 'INFO', 'message': 'Starting app'}
    """
    pattern = r'^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+(.+)$'
    match = re.match(pattern, line.strip())
    
    if match:
        return {
            'timestamp': match.group(1),
            'level': match.group(2),
            'message': match.group(3)
        }
    return None


def format_timestamp(timestamp: str, output_format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Format a timestamp string.
    
    Args:
        timestamp: Input timestamp string
        output_format: Output format string
        
    Returns:
        Formatted timestamp string
        
    Example:
        >>> format_timestamp("2024-01-01 10:00:00", "%d/%m/%Y")
        '01/01/2024'
    """
    try:
        dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        log.debug(f"Formatted timestamp: {dt}")
        return dt.strftime(output_format)
    except ValueError:
        return timestamp


def extract_level(line: str) -> Optional[str]:
    """
    Extract log level from a line.
    
    Args:
        line: Log line string
        
    Returns:
        Log level string or None
        
    Example:
        >>> extract_level("2024-01-01 10:00:00 ERROR Something failed")
        'ERROR'
    """
    levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
    for level in levels:
        if level in line.upper():
            return level
    return None


def filter_by_level(logs: List[str], level: str) -> List[str]:
    """
    Filter logs by level.
    
    Args:
        logs: List of log lines
        level: Target log level
        
    Returns:
        Filtered log lines
        
    Example:
        >>> filter_by_level(["INFO msg1", "ERROR msg2"], "ERROR")
        ['ERROR msg2']
    """
    return [log for log in logs if level.upper() in log.upper()]


def count_by_level(logs: List[str]) -> Dict[str, int]:
    """
    Count logs by level.
    
    Args:
        logs: List of log lines
        
    Returns:
        Dictionary with level counts
        
    Example:
        >>> count_by_level(["INFO a", "ERROR b", "INFO c"])
        {'INFO': 2, 'ERROR': 1}
    """
    counts = {}
    for log in logs:
        level = extract_level(log)
        if level:
            counts[level] = counts.get(level, 0) + 1
    return counts


def search_logs(logs: List[str], keyword: str, case_sensitive: bool = False) -> List[str]:
    """
    Search logs by keyword.
    
    Args:
        logs: List of log lines
        keyword: Search keyword
        case_sensitive: Whether search is case sensitive
        
    Returns:
        Matching log lines
        
    Example:
        >>> search_logs(["Error in module", "Info message"], "error", False)
        ['Error in module']
    """
    if case_sensitive:
        return [log for log in logs if keyword in log]
    return [log for log in logs if keyword.lower() in log.lower()]

