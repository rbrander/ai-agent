import os
from google.genai import types

def get_files_info(working_directory, directory="."):
  if type(directory) != str:
    return f'Error: "{directory}" is not a directory'

  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir == False:
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    file_names = os.listdir(target_dir)
    file_strings = []
    for filename in file_names:
      file_path = os.path.join(target_dir, filename)
      file_size = os.path.getsize(file_path)
      is_dir = os.path.isdir(file_path)
      file_strings.append(f"  - {filename}: file_size={file_size} bytes, is_dir={is_dir}")
    return "\n".join(file_strings)
  except Exception as e:
    return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
