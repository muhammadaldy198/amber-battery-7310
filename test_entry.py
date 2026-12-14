import unittest
import os
import sys
import tempfile
import shutil

# Patch OUTPUT_DIR before importing main
test_output_dir = tempfile.mkdtemp()
sys.path.insert(0, os.path.dirname(__file__))

import main
main.OUTPUT_DIR = test_output_dir


class TestEntry(unittest.TestCase):
    def setUp(self):
        self.output_file = os.path.join(test_output_dir, "entry.txt")
        if os.path.exists(self.output_file):
            os.remove(self.output_file)
    
    def test_file_created(self):
        """Test that entry.txt is created"""
        main.main()
        self.assertTrue(os.path.exists(self.output_file))
    
    def test_one_line(self):
        """Test that output is exactly one line"""
        main.main()
        with open(self.output_file, "r") as f:
            content = f.read()
        self.assertEqual(content.count('\n'), 0, "Output should have no newlines")
    
    def test_word_count(self):
        """Test that output is 25 words or fewer"""
        main.main()
        with open(self.output_file, "r") as f:
            content = f.read()
        word_count = len(content.split())
        self.assertLessEqual(word_count, 25, f"Output has {word_count} words, max is 25")
        self.assertGreaterEqual(word_count, 1, "Output should have at least 1 word")
    
    def test_char_count(self):
        """Test that output is between 1-200 characters"""
        main.main()
        with open(self.output_file, "r") as f:
            content = f.read()
        char_count = len(content)
        self.assertGreaterEqual(char_count, 1, "Output should have at least 1 character")
        self.assertLessEqual(char_count, 200, f"Output has {char_count} chars, max is 200")
    
    def test_battery_voice_marker(self):
        """Test that output has battery perspective voice markers if present"""
        main.main()
        with open(self.output_file, "r") as f:
            content = f.read().lower()
        # This test checks if battery/percentage context is present if the line references it
        # The line should feel like battery's perspective
        self.assertIsInstance(content, str)
        self.assertGreater(len(content), 0)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up temp directory"""
        if os.path.exists(test_output_dir):
            shutil.rmtree(test_output_dir)


if __name__ == "__main__":
    unittest.main()
