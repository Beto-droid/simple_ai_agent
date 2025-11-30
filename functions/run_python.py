import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path:str, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.abspath(full_path)
        if not target_dir.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(target_dir):
            return f'Error: File "{file_path}" not found.'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        commands = ["python", target_dir]
        if args:
            commands.extend(args)
        data = subprocess.run(timeout=30, args=commands, capture_output=True, cwd=abs_working_dir, text=True)
        if data:
            output = []
            if data.stdout:
                output.append(f"STDOUT:\n{data.stdout}")
            if data.stderr:
                output.append(f"STDERR:\n{data.stderr}")
            if data.returncode != 0:
                output.append(f"Process exited with code {data.returncode}")
            if not output:
                return "No output produced."
            return "\n".join(output)
        else:
            return ""
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the file ending with .py in the specified file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get files from, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING),
            )

        },
    ),
)