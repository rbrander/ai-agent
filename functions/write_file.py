import os
from google.genai import types

def write_file(working_directory, file_path, content):
  if type(file_path) != str:
    return f'Error: file_path is not a string'

  try:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
    if valid_target_dir == False:
      return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(file_path_abs):
      return f'Error: Cannot write to "{file_path}" as it is a directory'

    os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)

    with open(file_path_abs, "w") as f:
      f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

  except Exception as e:
    return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Given file content as a string, and a file path, this function will write contents to the file path (relative to the working directory)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content of the file to be written",
            ),
        },
    ),
)
