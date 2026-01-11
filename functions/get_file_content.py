import os
from google.genai import types

from config import MAX_CHARS

def get_file_content(working_directory, file_path):
  if type(file_path) != str:
    return f'Error: file_path is not a string'

  try:
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
    if valid_target_dir == False:
      return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(file_path_abs):
      return f'Error: File not found or is not a regular file: "{file_path}"'

    content = ""
    with open(file_path_abs, "r") as f:
      content += f.read(MAX_CHARS)

      # After reading the first MAX_CHARS...
      if f.read(1):
        content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return content

  except Exception as e:
    return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the text content of a file up to 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
