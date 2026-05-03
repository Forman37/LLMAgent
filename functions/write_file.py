import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        # File validation
        workingDirAbs = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(workingDirAbs, file_path))

        if os.path.isdir(file_path):
            return f'\tError: Cannot write to "{file_path}" as it is a directory'

        validTargetDir = os.path.commonpath([workingDirAbs, file_path]) == workingDirAbs

        if not validTargetDir:
            return f'\tError: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Make missing directories if needed
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        # Writing to file
        with open(file_path, "w") as f:
            f.write(content)
        return (
            f'\tSuccessfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"\tError: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to a file at file_path, creating parent directories as needed. Path must be inside the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to. Must be in working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING, description="Content to write to file."
            ),
        },
        required=["file_path", "content"],
    ),
)
