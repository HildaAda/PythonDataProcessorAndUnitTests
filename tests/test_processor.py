import unittest
import os
from processor import write_integers_to_file, read_and_print_integers

class TestFileProcessor(unittest.TestCase):

    def setUp(self):
        self.test_filename = "test_integer.txt"
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
    
    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_write_and_read(self):
        write_integers_to_file(self.test_filename)
        self.assertTrue(os.path.exists(self.test_filename))
        numbers = read_and_print_integers(self.test_filename, 50)
        self.assertEqual(len(numbers), 50)
        self.assertEqual(numbers, list(range(50)))

    def test_read_non_existent_file(self):
        self.assertFalse(os.path.exists(self.test_filename))
        
        with self.assertRaises(FileNotFoundError):
            read_and_print_integers(self.test_filename, 10)

    def test_read_malformed_file(self):
        with open(self.test_filename, 'w') as f:
            f.write("0\n")
            f.write("1\n")
            f.write("tämä ei ole luku\n")
            f.write("3\n")

        with self.assertRaises(ValueError):
            read_and_print_integers(self.test_filename, 10)

if __name__ == '__main__':
    unittest.main()

    