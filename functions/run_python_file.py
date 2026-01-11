import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
  if type(file_path) != str:
    return f'Error: file_path is not a string'

  try:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
    if valid_target_dir == False:
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    is_valid_file = os.path.exists(file_path_abs) and os.path.isfile(file_path_abs)
    if not is_valid_file:
      return f'Error: "{file_path}" does not exist or is not a regular file'

    if not file_path_abs.endswith('.py'):
      return f'Error: "{file_path}" is not a Python file'

    command = ["python3", file_path_abs]
    if args != None:
      command.extend(args)

    result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

    if result.returncode != 0:
      return f"Process exited with code {result.returncode}"

    output = ""
    if result.stderr == None and result.stdout == None:
      output = "No output produced"
    elif result.stderr != None and len(result.stderr) > 0:
      output = f"STDERR:{result.stderr}"
    elif result.stdout != None and len(result.stdout) > 0:
      output = f"STDOUT:{result.stdout}"

    return output

  except Exception as e:
    return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file, with optional args (relative to the working directory)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                  type=types.Type.STRING,
                  description="An argument to pass to the program"
                ),
                description="An optional list of arguments to pass to the program",
            ),
        },
    ),
)
