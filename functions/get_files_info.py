import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(full_path)
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(abs_file_path):
            return f'Error: "{directory}" is not a directory'
        files_info_lines = []
        for name in os.listdir(abs_file_path):
            full_file_path = os.path.join(abs_file_path, name)
            is_dir = os.path.isdir(full_file_path)
            size = os.path.getsize(full_file_path)
            line = f"- {name}: file_size={size} bytes, is_dir={is_dir}"
            files_info_lines.append(line)

        return "\n".join(files_info_lines)
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)