# import unittest
#
# from functions.get_files_info import get_files_info
#
#
# class TestGetFilesInfo(unittest.TestCase):
#     def test_get_files_info_non_working_dir(self):
#         result = get_files_info("calculator", "/bin")
#         expected = f'Error: Cannot list "/bin" as it is outside the permitted working directory'
#         self.assertEqual(result, expected)
#     def test_get_files_info_non_working_dir_2(self):
#         result = get_files_info("calculator", "../")
#         expected = f'Error: Cannot list "../" as it is outside the permitted working directory'
#         self.assertEqual(result, expected)
#     def test_get_files_info_non_working_dir_3(self):
#         result = get_files_info("calculator", ".")
#         self.assertIn("main.py", result)
#         self.assertIn("tests.py", result)
#         self.assertIn("pkg", result)
#         self.assertIn("is_dir=True", result)
#         self.assertIn("is_dir=False", result)
#     def test_get_files_info_non_working_dir_4(self):
#         result = get_files_info("calculator", "pkg")
#         self.assertIn("calculator.py", result)
#         self.assertIn("render.py", result)
#         self.assertIn("is_dir=False", result)
from functions.create_write_file import write_file
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file


def main():
    # 1) current directory
    # print("Result for current directory:")
    # result = get_files_info("calculator", ".")
    # print(result)
    #
    # print()  # blank line between sections
    #
    # # 2) 'pkg' directory
    # print("Result for 'pkg' directory:")
    # result = get_files_info("calculator", "pkg")
    # print(result)
    #
    # print()
    #
    # # 3) '/bin' directory
    # print('Result for \'/bin\' directory:')
    # result = get_files_info("calculator", "/bin")
    # print(result)
    #
    # print()
    #
    # # 4) '../' directory
    # print("Result for '../' directory:")
    # result = get_files_info("calculator", "../")
    # print(result)
    # print(get_file_content("calculator", "lorem.txt"))
    # print(get_file_content("calculator", "main.py"))
    # print(get_file_content("calculator", "pkg/calculator.py"))
    # print(get_file_content("calculator", "/bin/cat"))
    # print(get_file_content("calculator", "pkg/does_not_exist.py"))
    #
    # print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    # print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

    # print(run_python_file("calculator", "main.py"))
    # print(run_python_file("calculator", "main.py", ["3 + 5"]))
    # print(run_python_file("calculator", "tests.py"))
    # print(run_python_file("calculator", "../main.py"))
    # print(run_python_file("calculator", "nonexistent.py"))
    print(run_python_file("calculator", "lorem.txt"))



if __name__ == "__main__":
    main()
