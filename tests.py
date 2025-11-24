import unittest
from functions.get_files_info import get_files_info

class TestFunctions(unittest.TestCase):
    def test_get_files_info(self):
        result = '''Result for current directory:
- tests.py: file_size=1342 bytes, is_dir=False
- main.py: file_size=729 bytes, is_dir=False
- pkg: file_size=4096 bytes, is_dir=True'''
        output = get_files_info("calculator", ".")
        print(output)
        self.assertEqual(output, result)
    
    def test_get_files_info_pkg(self):
        result = '''Result for current directory:
- render.py: file_size=388 bytes, is_dir=False
- __pycache__: file_size=4096 bytes, is_dir=True
- calculator.py: file_size=1737 bytes, is_dir=False'''
        output = get_files_info("calculator", "pkg")
        print(output)
        self.assertEqual(output, result)

    def test_get_files_info_bin(self):
        result = '''Error: Cannot list "/bin" as it is outside the permitted working directory'''
        output = get_files_info("calculator", "/bin")
        print(output)
        self.assertEqual(output, result)

    def test_get_files_info_special(self):
        result = '''Error: Cannot list "../" as it is outside the permitted working directory'''
        output = get_files_info("calculator", "../")
        print(output)
        self.assertEqual(output, result)

if __name__ == "__main__":
    unittest.main()