import os

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        # File validation
        workingDirAbs = os.path.abspath(working_directory)

        # print(f"workingDirAbs : {workingDirAbs}")
        file_path = os.path.normpath(os.path.join(workingDirAbs, file_path))
        # print(f"targetDir : {targetDir}")

        if not os.path.isfile(file_path):
            return f'Error: "{file_path}" is not a file'

        validTargetDir = os.path.commonpath([workingDirAbs, file_path]) == workingDirAbs
        # print(f"validTargetDir : {validTargetDir}")

        if not validTargetDir:
            return f'\tError: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Reding file
        with open(file_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += (
                    f'[...File "{file_path}" is truncated at {MAX_CHARS} characters]'
                )
            return content

    except Exception as e:
        return f"\tError: {e}"
