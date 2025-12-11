"""
Tests for core log tracing functions
"""

import unittest
from logtracer import (
    parse_log_line,
    format_timestamp,
    extract_level,
    filter_by_level,
    count_by_level,
    search_logs
)


class TestParseLogLine(unittest.TestCase):
    def test_valid_log(self):
        result = parse_log_line("2024-01-01 10:00:00 INFO Starting")
        self.assertIsNotNone(result)
        self.assertEqual(result['level'], 'INFO')
    
    def test_invalid_log(self):
        result = parse_log_line("invalid log")
        self.assertIsNone(result)


class TestExtractLevel(unittest.TestCase):
    def test_extract_error(self):
        self.assertEqual(extract_level("ERROR: failed"), "ERROR")
    
    def test_no_level(self):
        self.assertIsNone(extract_level("no level here"))


class TestFilterByLevel(unittest.TestCase):
    def test_filter(self):
        logs = ["INFO a", "ERROR b", "INFO c"]
        result = filter_by_level(logs, "INFO")
        self.assertEqual(len(result), 2)


class TestCountByLevel(unittest.TestCase):
    def test_count(self):
        logs = ["INFO a", "ERROR b", "INFO c"]
        result = count_by_level(logs)
        self.assertEqual(result.get('INFO'), 2)


class TestSearchLogs(unittest.TestCase):
    def test_search(self):
        logs = ["Error found", "Info message"]
        result = search_logs(logs, "error", False)
        self.assertEqual(len(result), 1)


if __name__ == "__main__":
    unittest.main()

