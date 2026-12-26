# test_grepgyoza.py
"""
Tests for GrepGyoza module.
"""

import unittest
from grepgyoza import GrepGyoza

class TestGrepGyoza(unittest.TestCase):
    """Test cases for GrepGyoza class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GrepGyoza()
        self.assertIsInstance(instance, GrepGyoza)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GrepGyoza()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
