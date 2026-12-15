# test_chainvalidatorkit.py
"""
Tests for ChainValidatorKit module.
"""

import unittest
from chainvalidatorkit import ChainValidatorKit

class TestChainValidatorKit(unittest.TestCase):
    """Test cases for ChainValidatorKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainValidatorKit()
        self.assertIsInstance(instance, ChainValidatorKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainValidatorKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
